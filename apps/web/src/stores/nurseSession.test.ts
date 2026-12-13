import { createPinia, setActivePinia } from "pinia";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { api } from "@/api";
import type { ServerMessage } from "@/api";
import { useNurseSessionStore } from "./nurseSession";

const draft = (path: string, value: unknown): ServerMessage => ({
  type: "field.update", path, value, status: "AI 草稿", source_span: "原文", source: "ai",
});

let store: ReturnType<typeof useNurseSessionStore>;
beforeEach(async () => {
  setActivePinia(createPinia());
  store = useNurseSessionStore();
  await store.startNew();
});

describe("nurse session store", () => {
  it("starts empty: every field 未提及 and no triage level", () => {
    expect(store.active).toBe(true);
    expect(store.visitNo).toMatch(/^SIM-\d{6}$/);
    expect(Object.values(store.fields).every((f) => f.status === "未提及")).toBe(true);
    expect(store.triageLevel).toBeNull();
  });

  it("marks AI updates as AI 草稿 and never lets the server set the triage level", () => {
    store.applyServerMessage(draft("chief_complaint", "發燒"));
    expect(store.fields.chief_complaint.status).toBe("AI 草稿");
    store.applyServerMessage({ type: "flags.update", flags: [{ text: "血氧 93%", basis: "x" }] });
    expect(store.triageLevel).toBeNull();
  });

  it("does not let an AI update overwrite a nurse edit", async () => {
    await store.editField("chief_complaint", "呼吸喘");
    store.applyServerMessage(draft("chief_complaint", "發燒"));
    expect(store.fields.chief_complaint).toMatchObject({ value: "呼吸喘", status: "護理師已確認", source: "nurse_edit" });
  });

  it("confirming a draft keeps the AI value and marks it 護理師已確認", async () => {
    store.applyServerMessage(draft("tocc.travel", "無"));
    await store.confirmField("tocc.travel");
    expect(store.fields["tocc.travel"]).toMatchObject({ value: "無", status: "護理師已確認", source: "ai" });
  });

  it("confirms a whole section's AI drafts and leaves other sections alone (#113)", async () => {
    store.applyServerMessage(draft("tocc.occupation", "國小老師"));
    store.applyServerMessage(draft("tocc.travel_details", "上週去日本"));
    store.applyServerMessage(draft("chief_complaint", "發燒"));
    await store.editField("tocc.contact_details", "家人也咳嗽");
    await store.confirmSection("tocc");
    expect(store.fields["tocc.occupation"]).toMatchObject({ value: "國小老師", status: "護理師已確認", source: "ai" });
    expect(store.fields["tocc.travel_details"]).toMatchObject({ value: "上週去日本", status: "護理師已確認", source: "ai" });
    expect(store.fields["tocc.contact_details"]).toMatchObject({ value: "家人也咳嗽", source: "nurse_edit" });
    expect(store.fields.chief_complaint.status).toBe("AI 草稿");
  });

  it("section confirm sends one confirm per field, so each field gets its own audit record (#113)", async () => {
    const spy = vi.spyOn(api, "patchField");
    store.applyServerMessage(draft("hpi.onset", "昨晚"));
    store.applyServerMessage(draft("hpi.severity", "中度"));
    await store.confirmSection("hpi");
    expect(spy.mock.calls.map(([, path, change]) => [path, change])).toEqual([
      ["hpi.onset", { confirm: true }],
      ["hpi.severity", { confirm: true }],
    ]);
    spy.mockRestore();
  });

  it("section confirm never confirms TOCC 有／無 answers (#138 review)", async () => {
    const spy = vi.spyOn(api, "patchField");
    for (const p of ["tocc.fever_cough_cold", "tocc.travel", "tocc.contact", "tocc.cluster"]) store.applyServerMessage(draft(p, "無"));
    await store.confirmSection("tocc");
    expect(spy).not.toHaveBeenCalled();
    for (const p of ["tocc.fever_cough_cold", "tocc.travel", "tocc.contact", "tocc.cluster"]) expect(store.fields[p].status).toBe("AI 草稿");
    spy.mockRestore();
  });

  it("section confirm never confirms vital signs, BP site, 量測禁忌 or the wristband (#113, #19, #137)", async () => {
    const spy = vi.spyOn(api, "patchField");
    const safety = [
      ["measurement.vitals.bp_sys", 2],
      ["measurement.vitals.hr", 92],
      ["measurement.vitals.bp_site", "右手"],
      ["measurement.restrictions", ["左手：洗腎瘻管"]],
      ["measurement.wristband_no_treatment", true],
    ] as const;
    for (const [path, value] of safety) store.applyServerMessage(draft(path, value));
    await store.confirmSection("measurement");
    expect(spy).not.toHaveBeenCalled();
    for (const [path] of safety) expect(store.fields[path].status).toBe("AI 草稿");
    spy.mockRestore();
  });

  it("clearing a field sends it back to 未提及", async () => {
    await store.editField("chief_complaint", "發燒");
    await store.editField("chief_complaint", "");
    expect(store.fields.chief_complaint).toMatchObject({ value: null, status: "未提及" });
    store.applyServerMessage(draft("chief_complaint", "新 AI 值"));
    expect(store.fields.chief_complaint.value).toBeNull();
  });

  it("blocks saving until drafts are handled and a level is entered", async () => {
    store.applyServerMessage(draft("chief_complaint", "發燒"));
    expect(store.canConfirm).toBe(false);
    expect(store.blockers).toHaveLength(2);
    await store.confirmField("chief_complaint");
    expect(store.blockers).toEqual(["尚未輸入檢傷級數"]);
    store.setTriageLevel(3);
    expect(store.canConfirm).toBe(true);
    expect(await store.confirmSession()).toBe(true);
    expect(store.confirmed).toBe(true);
  });

  it("refuses to confirm without a level even if the api would accept", async () => {
    expect(await store.confirmSession()).toBe(false);
    expect(store.status).toBe("in_progress");
  });

  it("is read-only after confirmation", async () => {
    store.setTriageLevel(2);
    await store.confirmSession();
    store.setTriageLevel(5);
    await store.editField("chief_complaint", "改了");
    expect(store.triageLevel).toBe(2);
    expect(store.fields.chief_complaint.value).toBeNull();
  });

  it("opens a patient who finished intake by 就診號 and takes the session", async () => {
    const { session_id } = await api.createSession("patient");
    await api.addTextInput(session_id, "發燒、咳嗽", "patient");
    const { visit_no } = await api.finishIntake(session_id);
    expect(await store.openByVisitNo(visit_no.toLowerCase())).toBe(true);
    expect(store.status).toBe("in_progress");
    expect(store.segments[0]).toMatchObject({ speaker: "patient", source: "patient_input" });
  });

  it("reports an unknown 就診號", async () => {
    expect(await store.openByVisitNo("SIM-999999")).toBe(false);
    expect(store.error).toBe("找不到這個就診號");
  });

  it("only records after the patient consents", () => {
    store.startRecording();
    expect(store.recording).toBe(false);
    store.setConsent("yes");
    store.startRecording();
    expect(store.recording).toBe(true);
  });
});

describe("mock api rules the real api must also follow", () => {
  it("rejects confirm while an AI draft remains", async () => {
    const { session_id } = await api.createSession("nurse");
    const seen: string[] = [];
    const conn = api.connect(session_id, "nurse", { onMessage: (m) => seen.push(m.type) });
    conn.send({ type: "recording.start" });
    await new Promise((r) => setTimeout(r, 2300)); // first scripted draft arrives at ~1.9 s
    expect(seen).toContain("field.update");
    await expect(api.confirmSession(session_id, { triage_level: 3 })).rejects.toMatchObject({ status: 409, code: "drafts_unconfirmed" });
    conn.close();
  });

  it("never sends drafts or flags to the patient connection", async () => {
    const { session_id } = await api.createSession("patient");
    const seen: string[] = [];
    const conn = api.connect(session_id, "patient", { onMessage: (m) => seen.push(m.type) });
    conn.send({ type: "recording.start" });
    conn.send({ type: "recording.stop" }); // like the real api, the transcript comes after the recording stops
    await new Promise((r) => setTimeout(r, 3500));
    conn.close();
    expect(seen).toContain("transcript.segment");
    expect(seen).not.toContain("field.update");
    expect(seen).not.toContain("flags.update");
  });
});

describe("speaker roles in the store (#102)", () => {
  it("applies a speaker update from the api and sends the nurse's correction", async () => {
    const store = useNurseSessionStore();
    await store.startNew();
    store.applyServerMessage({ type: "transcript.segment", segment_id: "s1", speaker: "unknown", text: "嗯", start: 0, end: 1, final: true });
    store.applyServerMessage({ type: "transcript.speaker", segment_id: "s1", speaker: "patient", speaker_source: "ai" });
    expect(store.segments[0]).toMatchObject({ speaker: "patient", speaker_source: "ai" });

    const spy = vi.spyOn(api, "patchSpeaker").mockResolvedValue({ segment_id: "s1", speaker: "family", speaker_source: "nurse" });
    await store.setSpeaker("s1", "family");
    expect(spy).toHaveBeenCalledWith(store.sessionId, "s1", "family");
    expect(store.segments[0]).toMatchObject({ speaker: "family", speaker_source: "nurse" });
    spy.mockRestore();
  });
});
