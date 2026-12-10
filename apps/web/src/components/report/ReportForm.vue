<script setup lang="ts">
// C4: the editable draft form. Rows come from the schema; every change goes up as an event.
import { CheckCheck } from "@lucide/vue";
import FieldRow from "./FieldRow.vue";
import { Button } from "@/components/ui/button";
import { Card, CardHeader, CardTitle } from "@/components/ui/card";
import type { FieldValue, ReportFields } from "@/api";
import { fieldDefs, sectionDrafts, sections, type SectionId } from "@/report/schema";

defineProps<{ fields: ReportFields; selectedPath: string | null; readonly?: boolean }>();
defineEmits<{
  select: [path: string];
  edit: [path: string, value: FieldValue];
  confirm: [path: string];
  confirmSection: [section: SectionId];
}>();

const draftCount = (fields: ReportFields, section: string) =>
  fieldDefs.filter((d) => d.section === section && fields[d.path]?.status === "AI 草稿").length;
// Drafts left for one-by-one confirmation because they are safety fields (vital signs, BP site, 量測禁忌, wristband).
const safetyDraftCount = (fields: ReportFields, section: SectionId) =>
  draftCount(fields, section) - sectionDrafts(fields, section).length;
</script>

<template>
  <div class="grid gap-3">
    <Card v-for="section in sections" :key="section.id" class="compact:gap-1 compact:pt-2 compact:pb-1">
      <CardHeader>
        <CardTitle class="flex items-center justify-between gap-3">
          {{ section.label }}
          <span v-if="draftCount(fields, section.id)" class="text-base font-semibold text-warning-foreground">
            {{ draftCount(fields, section.id) }} 項待確認
          </span>
        </CardTitle>
        <!-- #113: confirm the section's AI drafts at once; safety fields stay one by one. -->
        <div
          v-if="!readonly && draftCount(fields, section.id)"
          class="flex flex-wrap items-center gap-x-3 gap-y-1"
        >
          <Button
            v-if="sectionDrafts(fields, section.id).length"
            variant="outline"
            data-action="confirm-section"
            @click="$emit('confirmSection', section.id)"
          >
            <CheckCheck aria-hidden="true" />
            確認本區 AI 草稿（{{ sectionDrafts(fields, section.id).length }} 項）
          </Button>
          <p v-if="safetyDraftCount(fields, section.id)" class="text-base text-muted-foreground">
            生命徵象、量測禁忌、手圈與 TOCC 有無請逐項確認
          </p>
        </div>
      </CardHeader>
      <!-- Faint separators only: rows are told apart by spacing, not boxes. -->
      <ul class="divide-y divide-border/15">
        <FieldRow
          v-for="def in fieldDefs.filter((d) => d.section === section.id)"
          :key="def.path"
          :def="def"
          :field="fields[def.path]"
          :selected="selectedPath === def.path"
          :readonly="readonly"
          @select="$emit('select', $event)"
          @edit="(p, v) => $emit('edit', p, v)"
          @confirm="$emit('confirm', $event)"
        />
      </ul>
    </Card>
  </div>
</template>
