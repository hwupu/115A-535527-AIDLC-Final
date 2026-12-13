// @vitest-environment happy-dom
import { mount } from "@vue/test-utils";
import { describe, expect, it } from "vitest";
import FieldRow from "./FieldRow.vue";
import type { Field, FieldValue } from "@/api";
import { fieldDefByPath } from "@/report/schema";

const def = fieldDefByPath("chief_complaint")!;
const row = (field: Field<FieldValue>) => mount(FieldRow, { props: { def, field } });

describe("FieldRow source (#24)", () => {
  it("shows the quote of an AI draft and no hint", () => {
    const w = row({ value: "發燒", status: "AI 草稿", source_span: "從昨天開始發燒", source: "ai" });
    expect(w.text()).toContain("來源：「從昨天開始發燒」");
    expect(w.find("[data-testid=no-source]").exists()).toBe(false);
  });

  it("says a value the nurse typed has no transcript source", () => {
    const w = row({ value: "胸痛", status: "護理師已確認", source_span: null, source: "nurse_edit" });
    expect(w.get("[data-testid=no-source]").text()).toBe("護理師填寫，沒有逐字稿來源");
    expect(w.text()).not.toContain("來源：「");
  });

  it("says a value the patient entered has no transcript source", () => {
    const w = row({ value: "頭痛", status: "AI 草稿", source_span: null, source: "patient_input" });
    expect(w.get("[data-testid=no-source]").text()).toBe("病患填寫，沒有逐字稿來源");
  });

  it("asks the nurse to check an AI value that has no quote", () => {
    const w = row({ value: "咳嗽", status: "AI 草稿", source_span: null, source: "ai" });
    expect(w.get("[data-testid=no-source]").text()).toBe("沒有逐字稿來源，請核對");
  });

  it("shows no hint for an empty field", () => {
    const w = row({ value: null, status: "未提及", source_span: null, source: "ai" });
    expect(w.find("[data-testid=no-source]").exists()).toBe(false);
  });
});
