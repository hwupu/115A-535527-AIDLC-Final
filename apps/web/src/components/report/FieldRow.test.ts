// @vitest-environment happy-dom
import { mount } from "@vue/test-utils";
import { describe, expect, it } from "vitest";
import FieldRow from "./FieldRow.vue";
import type { Field, FieldValue } from "@/api";
import { fieldDefs } from "@/report/schema";

const def = fieldDefs.find((d) => d.path === "chief_complaint")!;
const field = (over: Partial<Field<FieldValue>>): Field<FieldValue> => ({
  value: "發燒、咳嗽",
  status: "AI 草稿",
  source_span: "從昨天開始發燒、咳嗽",
  source: "ai",
  ...over,
});
const hint = (w: ReturnType<typeof mount>) => w.find('[data-test="no-source"]');

describe("FieldRow source line (C5, #24)", () => {
  it("shows the quote, and no hint, when the field has a source", () => {
    const w = mount(FieldRow, { props: { def, field: field({}) } });
    expect(w.text()).toContain("來源：「從昨天開始發燒、咳嗽」");
    expect(hint(w).exists()).toBe(false);
  });

  it("asks the nurse to check an AI value that has no quote", () => {
    const w = mount(FieldRow, { props: { def, field: field({ source_span: null }) } });
    expect(hint(w).text()).toBe("沒有逐字稿來源，請核對");
  });

  it("says the nurse filled it in when the nurse entered the value", () => {
    const w = mount(FieldRow, {
      props: { def, field: field({ status: "護理師已確認", source_span: null, source: "nurse_edit" }) },
    });
    expect(hint(w).text()).toBe("護理師填寫，沒有逐字稿來源");
  });

  it.each([null, "", []])("shows nothing for an empty field (%o)", (value) => {
    const w = mount(FieldRow, { props: { def, field: field({ value, status: "未提及", source_span: null }) } });
    expect(hint(w).exists()).toBe(false);
  });

  it("hides the hint while editing", async () => {
    const w = mount(FieldRow, { props: { def, field: field({ source_span: null }) } });
    await w.find('[data-action="edit"]').trigger("click");
    expect(hint(w).exists()).toBe(false);
  });
});
