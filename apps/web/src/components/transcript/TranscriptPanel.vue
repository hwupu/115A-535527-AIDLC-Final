<script setup lang="ts">
// C3 / C5 contract: props (segments, highlight) only. `highlight` is the source sentence of the field the nurse tapped.
// C3: segments appear as they arrive, with a timestamp; partial (not final) results are marked in words.
// C5: exact-substring highlight per line (the api only keeps quotes found in the transcript). If the quote is
// not in the transcript at all, say so instead of silently highlighting nothing (#24).
import { ArrowDown } from "@lucide/vue";
import { computed, nextTick, ref, watch } from "vue";
import type { Speaker, TranscriptSegment } from "@/api";
import { timestamp } from "./timestamp";

const props = defineProps<{ segments: TranscriptSegment[]; highlight: string | null; speakerRoles?: boolean }>();
const emit = defineEmits<{ speaker: [segmentId: string, speaker: Speaker] }>();
const box = ref<HTMLElement | null>(null);

const NAMES: Record<Speaker, string> = { nurse: "護理師", patient: "病患", family: "家屬", unknown: "未判斷" };
const pending = (s: TranscriptSegment) => s.speaker_source === "pending";
const label = (s: TranscriptSegment) => (pending(s) ? "AI 判斷中…" : NAMES[s.speaker] ?? "病患");
// #102: the nurse picks the speaker directly. A tap-to-cycle button was tried first: reaching 護理師
// took up to three taps, each one sent and re-drafted, and the label seemed to jump (live test 12/13).
const CHOICES: Speaker[] = ["nurse", "patient", "family"];
const optionText = (s: TranscriptSegment, c: Speaker) => NAMES[c] + (c === s.speaker && s.speaker_source === "ai" ? "（AI）" : "");
function pick(s: TranscriptSegment, e: Event) {
  const value = (e.target as HTMLSelectElement).value as Speaker;
  if (CHOICES.includes(value) && value !== s.speaker) emit("speaker", s.segment_id, value);
}
const editable = (s: TranscriptSegment) => !!props.speakerRoles && s.source !== "patient_input";

function parts(text: string) {
  const span = props.highlight;
  const i = span ? text.indexOf(span) : -1;
  return i < 0 || !span ? { before: text, match: "", after: "" } : { before: text.slice(0, i), match: span, after: text.slice(i + span.length) };
}

// "Not found" uses the same text the api checks quotes against (transcript_of in services/api/app/main.py):
// lines joined with "\n", and with speaker roles on, known speakers labelled "病患：…". A quote that carries a
// label or spans two lines is still in the transcript, so it must not be reported missing (#171 review).
const LABELS: Partial<Record<Speaker, string>> = { nurse: "護理師", patient: "病患", family: "家屬" };
const joined = (labelled: boolean) =>
  props.segments.map((s) => (labelled && LABELS[s.speaker] ? `${LABELS[s.speaker]}：${s.text}` : s.text)).join("\n");
const missing = computed(() => {
  const span = props.highlight;
  if (!span) return false;
  return !joined(false).includes(span) && !(props.speakerRoles && joined(true).includes(span));
});

// Follow new lines only while the list is at the bottom; after scrolling up to read, offer a button instead.
const following = ref(true);
const unseen = ref(0);
const NEAR_BOTTOM_PX = 48;
function onScroll() {
  const el = box.value;
  if (!el) return;
  following.value = el.scrollHeight - el.scrollTop - el.clientHeight <= NEAR_BOTTOM_PX;
  if (following.value) unseen.value = 0;
}
function toBottom() {
  const el = box.value;
  if (el) el.scrollTop = el.scrollHeight;
  following.value = true;
  unseen.value = 0;
}

const last = computed(() => props.segments.at(-1));
watch(
  () => [props.segments.length, last.value?.text] as const,
  async ([length], [before]) => {
    await nextTick();
    if (following.value) toBottom();
    else if (length > (before ?? 0)) unseen.value += length - (before ?? 0);
  },
);
watch(
  () => props.highlight,
  async () => {
    await nextTick();
    box.value?.querySelector("mark")?.scrollIntoView({ block: "center", behavior: "smooth" });
  },
);
</script>

<template>
  <section class="relative flex min-h-0 flex-1 flex-col rounded-lg border border-border bg-card" aria-label="逐字稿">
    <h2 class="px-3 pt-2 text-lg font-bold">逐字稿</h2>
    <p v-if="missing" class="mx-3 mt-1 rounded-md bg-muted px-2 py-1 text-base" role="status" data-test="highlight-missing">
      逐字稿中找不到這句來源：「{{ highlight }}」，請直接核對欄位內容。
    </p>
    <div ref="box" class="min-h-48 flex-1 overflow-y-auto px-3 pt-1 pb-2" aria-live="polite" @scroll="onScroll">
      <p v-if="!segments.length" class="text-lg text-muted-foreground">尚無內容。開始錄音後，對話會顯示在這裡。</p>
      <ul class="grid gap-1.5">
        <li
          v-for="s in segments"
          :key="s.segment_id"
          class="grid grid-cols-[3.25rem_1fr] items-baseline gap-x-2 text-lg"
          :data-final="s.final"
        >
          <time
            v-if="timestamp(s)"
            class="text-base text-muted-foreground tabular-nums"
            :datetime="`PT${Math.floor(s.start)}S`"
            :aria-label="`錄音第 ${timestamp(s)}`"
          >{{ timestamp(s) }}</time>
          <span v-else class="text-base text-muted-foreground" aria-hidden="true">—</span>
          <span :class="!s.final && 'text-muted-foreground'">
            <!-- Speaker as plain text, not a pill: the patient's lines get the darker colour. -->
            <select
              v-if="editable(s)"
              data-action="speaker"
              class="mr-1 rounded border border-border bg-card px-1 font-bold hover:bg-muted"
              :class="s.speaker === 'nurse' || pending(s) ? 'text-muted-foreground' : 'text-primary'"
              :value="s.speaker"
              :aria-label="`說話者：${label(s)}${s.speaker_source === 'ai' ? '（AI 判斷）' : ''}，可改`"
              @change="pick(s, $event)"
            >
              <!-- The AI labels every recorded line; the nurse only fixes what it got wrong (or could not tell). -->
              <option v-if="s.speaker === 'unknown'" value="unknown" disabled>{{ label(s) }}</option>
              <option v-for="c in CHOICES" :key="c" :value="c">{{ optionText(s, c) }}</option>
            </select><span v-if="editable(s)" class="mr-1 font-bold">：</span>
            <span v-else class="mr-1 font-bold" :class="s.speaker === 'nurse' ? 'text-muted-foreground' : 'text-primary'">{{ label(s) }}<span v-if="s.source === 'patient_input'" class="font-normal">（自行輸入）</span>：</span>
            {{ parts(s.text).before }}<mark v-if="parts(s.text).match" class="rounded bg-warning px-1 text-warning-foreground">{{ parts(s.text).match }}</mark>{{ parts(s.text).after }}
            <span v-if="!s.final" class="ml-1 text-base italic" data-test="partial">（辨識中…）</span>
          </span>
        </li>
      </ul>
    </div>
    <button
      v-if="unseen > 0"
      type="button"
      class="absolute bottom-3 left-1/2 flex min-h-12 -translate-x-1/2 items-center gap-1.5 rounded-full bg-primary px-4 text-base font-semibold text-primary-foreground shadow"
      data-test="new-lines"
      @click="toBottom"
    >
      <ArrowDown class="size-5" aria-hidden="true" />
      {{ unseen }} 則新內容
    </button>
  </section>
</template>
