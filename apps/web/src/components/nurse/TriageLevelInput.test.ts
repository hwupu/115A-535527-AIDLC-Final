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
  to_assess: [
    { text: "休克", level: 1 },
    { text: "無意識(GCS3-8)", level: 1 },
    { text: "氣喘且 PEFR 為<40%的預期值(重度)", level: 2 },
    { text: "血行動力循環不足", level: 2 },
    { text: "意識程度改變(GCS9-13)", level: 2 },
    { text: "發燒(免疫功能缺陷)", level: 2 },
    { text: "發燒疑似敗血症", level: 2 },
  ],
  uses_drafts: false,
  note: "",
};

describe("TriageLevelInput with a TTAS reference (#115)", () => {
  it("shows the reference but never selects a level for the nurse", () => {
    const w = mount(TriageLevelInput, { props: { modelValue: null, reference: matched } });
    const text = w.get("[data-testid=ttas-reference]").text();
    expect(text).toContain("TTAS 參考級數：第 3 級");
    expect(text).toContain("輕度呼吸窘迫(92-94%)");
    // #140 review: every stricter criterion is listed with the level, none cut off.
    expect(text).toContain("也請評估較重的條件");
    for (const c of matched.to_assess) expect(text).toContain(c.text);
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
      to_assess: [
        { text: "急性中樞重度疼痛(8-10)", level: 2 },
        { text: "疑似心因性胸痛/胸悶", level: 2 },
        { text: "急性撕裂性疼痛", level: 2 },
        { text: "休克", level: 1 },
        { text: "急性中樞中度疼痛(4-7)", level: 3 },
        { text: "急性周邊重度疼痛(8-10)-肋膜性/胸壁", level: 3 },
        { text: "急性中樞輕度疼痛(<4)", level: 4 },
      ],
    };
    const text = mount(TriageLevelInput, { props: { modelValue: null, reference: needs } }).get("[data-testid=ttas-reference]").text();
    expect(text).toContain("胸痛/胸悶");
    expect(text).toContain("疑似心因性胸痛/胸悶（第 2 級）");
    expect(text).toContain("休克（第 1 級）"); // levels 1-2 are never cut off
    expect(text).toContain("急性周邊重度疼痛(8-10)-肋膜性/胸壁"); // then two milder ones
    expect(text).not.toContain("急性中樞輕度疼痛(<4)");
  });

  it("shows no level while an input is still an AI draft", () => {
    const waiting: TtasReference = { ...matched, status: "awaiting_confirmation", level: null, complaint: null, criterion: null, to_assess: [], uses_drafts: true };
    const text = mount(TriageLevelInput, { props: { modelValue: null, reference: waiting } }).get("[data-testid=ttas-reference]").text();
    expect(text).toBe("TTAS 參考級數：確認主訴與生命徵象後顯示");
  });

  it("shows nothing without a chief complaint", () => {
    const none: TtasReference = { ...matched, status: "no_complaint", level: null, complaint: null, criterion: null, matched_complaints: [] };
    expect(mount(TriageLevelInput, { props: { modelValue: null, reference: none } }).find("[data-testid=ttas-reference]").exists()).toBe(false);
  });
});
