// @vitest-environment happy-dom
import { mount, flushPromises } from "@vue/test-utils";
import { createPinia, setActivePinia } from "pinia";
import { beforeEach, describe, expect, it, vi } from "vitest";
import NurseSession from "./NurseSession.vue";
import { useNurseSessionStore } from "@/stores/nurseSession";

// Smoke test of the whole nurse workflow through the real components and the mock api.
describe("nurse session screen", () => {
  beforeEach(() => setActivePinia(createPinia()));

  it("goes from consent to a saved report, and never fills the triage level itself", async () => {
    const store = useNurseSessionStore();
    await store.startNew();
    const wrapper = mount(NurseSession);

    expect(wrapper.text()).toContain("病患是否同意錄音");
    await wrapper.findAll("button").find((b) => b.text().includes("同意，可以錄音"))!.trigger("click");
    expect(wrapper.text()).not.toContain("病患是否同意錄音");

    // AI drafts a field and flags something: both are labelled as suggestions for the nurse.
    store.applyServerMessage({ type: "field.update", path: "chief_complaint", value: "呼吸喘", status: "AI 草稿", source_span: "我喘到走不動", source: "ai" });
    store.applyServerMessage({ type: "flags.update", flags: [{ text: "血氧 93%（建議留意）", basis: "血氧九十三" }] });
    await flushPromises();
    expect(wrapper.text()).toContain("AI 草稿");
    expect(wrapper.text()).toContain("建議留意");
    expect(wrapper.text()).toContain("來源：「我喘到走不動」");

    // The triage level starts empty and saving is refused, with the reasons listed.
    expect(store.triageLevel).toBeNull();
    const save = () => wrapper.findAll("button").find((b) => b.text().includes("確認並儲存"))!;
    await save().trigger("click");
    expect(wrapper.text()).toContain("還不能儲存");
    expect(wrapper.text()).toContain("1 項 AI 草稿未確認");

    // The nurse confirms the draft, picks the level herself and saves.
    await wrapper.findAll("button").find((b) => b.text().trim() === "確認")!.trigger("click");
    await flushPromises();
    await wrapper.find('button[aria-label="第 3 級"]').trigger("click");
    await save().trigger("click");
    await flushPromises();
    await vi.waitFor(() => expect(store.confirmed).toBe(true)); // the mock api answers after a short delay
    await flushPromises();
    expect(wrapper.text()).toContain("報告已儲存");
    // The printed record carries the level the nurse picked.
    expect(wrapper.text()).toContain("檢傷級數：第 3 級（護理師判定）");
  });

  it("confirms a section's AI drafts with one button, but vital signs stay one by one (#113)", async () => {
    const store = useNurseSessionStore();
    await store.startNew();
    const wrapper = mount(NurseSession);
    const ai = (path: string, value: unknown) =>
      store.applyServerMessage({ type: "field.update", path, value, status: "AI 草稿", source_span: "原文", source: "ai" });
    ai("tocc.travel", "無");
    ai("tocc.occupation", "國小老師");
    ai("measurement.vitals.bp_sys", 2);
    ai("measurement.vitals.bp_site", "右手");
    await flushPromises();

    const sectionButtons = () => wrapper.findAll('button[data-action="confirm-section"]');
    expect(sectionButtons().map((b) => b.text())).toEqual(["確認本區 AI 草稿（2 項）", "確認本區 AI 草稿（1 項）"]);
    expect(wrapper.text()).toContain("生命徵象、量測禁忌與手圈請逐項確認");

    await sectionButtons()[0].trigger("click"); // TOCC
    await flushPromises();
    expect(store.fields["tocc.travel"].status).toBe("護理師已確認");
    expect(store.fields["tocc.occupation"].status).toBe("護理師已確認");

    await wrapper.find('button[data-action="confirm-section"]').trigger("click"); // 量測禁忌與生命徵象
    await flushPromises();
    expect(store.fields["measurement.vitals.bp_site"].status).toBe("護理師已確認");
    expect(store.fields["measurement.vitals.bp_sys"].status).toBe("AI 草稿");
    // Only the safety field is left, so the section button is gone and the reminder stays.
    expect(sectionButtons()).toHaveLength(0);
    expect(wrapper.text()).toContain("生命徵象、量測禁忌與手圈請逐項確認");
    expect(store.blockers).toContain("還有 1 項 AI 草稿未確認");
  });

  it("shows the 量測禁忌 reminder and asks for the wristband", async () => {
    const store = useNurseSessionStore();
    await store.startNew();
    const wrapper = mount(NurseSession);
    store.applyServerMessage({ type: "field.update", path: "measurement.restrictions", value: ["左手：洗腎瘻管"], status: "AI 草稿", source_span: "左手有洗腎的瘻管", source: "ai" });
    await flushPromises();
    expect(wrapper.text()).toContain("量測禁忌：左手：洗腎瘻管");
    expect(wrapper.text()).toContain("尚未確認手圈");
    await wrapper.findAll("button").find((b) => b.text().includes("尚未確認手圈"))!.trigger("click");
    await flushPromises();
    expect(wrapper.text()).toContain("已戴手圈 ✓");
  });
});
