<script setup lang="ts">
// 檢傷級數 is decided and entered by the nurse only. It starts empty and nothing from the api or AI can set it.
import { computed } from "vue";
import { Button } from "@/components/ui/button";
import type { TriageLevel, TtasReference } from "@/api";

// reference: the TTAS lookup from the api (#115). It is shown only; it never selects a level.
const props = defineProps<{ modelValue: TriageLevel | null; disabled?: boolean; reference?: TtasReference | null }>();

// Criteria the nurse still has to assess. Levels 1-2 are never cut off; when no level matched, two milder
// ones follow. The api already lists the complaint's own criteria first.
const toAssess = computed(() => {
  const all = props.reference?.to_assess ?? [];
  const severe = all.filter((c) => c.level <= 2);
  return props.reference?.status === "matched" ? all : [...severe, ...all.filter((c) => c.level > 2).slice(0, 2)];
});
const assessText = computed(() => toAssess.value.map((c) => `${c.text}（第 ${c.level} 級）`).join("、"));
defineEmits<{ "update:modelValue": [value: TriageLevel | null] }>();

const levels: TriageLevel[] = [1, 2, 3, 4, 5];
</script>

<template>
  <fieldset class="flex flex-wrap items-center gap-2" :disabled="disabled">
    <legend class="sr-only">檢傷級數</legend>
    <span class="text-lg font-bold">檢傷級數（由護理師決定）</span>
    <Button
      v-for="n in levels"
      :key="n"
      :variant="modelValue === n ? 'default' : 'outline'"
      size="icon"
      class="text-xl"
      :aria-pressed="modelValue === n"
      :aria-label="`第 ${n} 級`"
      @click="$emit('update:modelValue', modelValue === n ? null : n)"
    >
      {{ n }}
    </Button>
    <div v-if="reference && reference.status === 'matched'" class="basis-full text-base text-muted-foreground" data-testid="ttas-reference">
      <p>TTAS 參考級數：第 {{ reference.level }} 級（{{ reference.complaint?.name }}・{{ reference.criterion?.text }}）；僅供參考，請自行判定</p>
      <p v-if="toAssess.length">也請評估較重的條件：{{ assessText }}</p>
    </div>
    <p v-else-if="reference && reference.status === 'needs_assessment'" class="basis-full text-base text-muted-foreground" data-testid="ttas-reference">
      TTAS 參考：{{ reference.matched_complaints.map((c) => c.name).join("、") }}，單靠生命徵象無法對照，請評估：{{ assessText }}
    </p>
    <p v-else-if="reference && reference.status === 'awaiting_confirmation'" class="basis-full text-base text-muted-foreground" data-testid="ttas-reference">
      TTAS 參考級數：確認主訴與生命徵象後顯示
    </p>
    <p v-else-if="reference && reference.status === 'unknown_complaint'" class="basis-full text-base text-muted-foreground" data-testid="ttas-reference">
      TTAS 參考：這個主訴還沒有對照表
    </p>
  </fieldset>
</template>
