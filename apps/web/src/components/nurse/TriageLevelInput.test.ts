// @vitest-environment happy-dom
import { mount } from "@vue/test-utils";
import { describe, expect, it } from "vitest";
import TriageLevelInput from "./TriageLevelInput.vue";
import type { TtasReference } from "@/api";

const matched: TtasReference = {
  status: "matched",
  level: 3,
  complaint: { code: "A0101", name: "呼吸短促" },
  criterion: { code: "A010110", text: "輕度呼吸窘迫(92-94%)", level: 3 },
  matched_complaints: [{ code: "A0101", name: "呼吸短促" }],
  to_assess: [],
  uses_drafts: true,
  note: "",
};

describe("TriageLevelInput with a TTAS reference (#115)", () => {
  it("shows the reference but never selects a level for the nurse", () => {
    const w = mount(TriageLevelInput, { props: { modelValue: null, reference: matched } });
    const text = w.get("[data-testid=ttas-reference]").text();
    expect(text).toContain("TTAS 參考級數：第 3 級");
    expect(text).toContain("輕度呼吸窘迫(92-94%)");
    expect(text).toContain("含未確認的 AI 草稿");
    expect(w.findAll("[aria-pressed=true]")).toHaveLength(0);
    expect(w.emitted("update:modelValue")).toBeUndefined();
  });

  it("lists what the nurse must assess when the numbers decide nothing", () => {
    const needs: TtasReference = {
      ...matched,
      status: "needs_assessment",
      level: null,
      complaint: null,
      criterion: null,
      matched_complaints: [{ code: "A0202", name: "胸痛/胸悶" }],
      to_assess: [{ text: "休克", level: 1 }, { text: "疑似心因性胸痛/胸悶", level: 2 }],
    };
    const text = mount(TriageLevelInput, { props: { modelValue: null, reference: needs } }).get("[data-testid=ttas-reference]").text();
    expect(text).toContain("胸痛/胸悶");
    expect(text).toContain("疑似心因性胸痛/胸悶（第 2 級）");
  });

  it("shows nothing without a chief complaint", () => {
    const none: TtasReference = { ...matched, status: "no_complaint", level: null, complaint: null, criterion: null, matched_complaints: [] };
    expect(mount(TriageLevelInput, { props: { modelValue: null, reference: none } }).find("[data-testid=ttas-reference]").exists()).toBe(false);
  });
});
