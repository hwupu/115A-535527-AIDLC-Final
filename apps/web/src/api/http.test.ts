import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { httpClient } from "./http";

class FakeSocket {
  static OPEN = 1;
  static CONNECTING = 0;
  static last: FakeSocket;
  readyState = FakeSocket.OPEN;
  sent: (string | Blob)[] = [];
  onopen: (() => void) | null = null;
  onmessage: ((e: { data: string }) => void) | null = null;
  onclose: (() => void) | null = null;
  constructor(public url: string) {
    FakeSocket.last = this;
  }
  send(data: string | Blob) {
    this.sent.push(data);
  }
  close() {}
}

const types = () => FakeSocket.last.sent.map((d) => (typeof d === "string" ? JSON.parse(d).type : "audio"));

beforeEach(() => {
  vi.stubGlobal("WebSocket", FakeSocket);
  vi.stubGlobal("location", { protocol: "http:", host: "localhost:5173" });
});
afterEach(() => vi.unstubAllGlobals());

describe("http realtime connection: audio (#83, #112)", () => {
  it("sends parts of an open recording as they are, so the recording light does not blink", () => {
    const conn = httpClient.connect("s1", "nurse", { onMessage: () => {} });
    conn.send({ type: "recording.start" });
    conn.sendAudio(new Blob(["part 1"]));
    conn.sendAudio(new Blob(["part 2"]));
    conn.send({ type: "recording.stop" });
    expect(types()).toEqual(["recording.start", "audio", "audio", "recording.stop"]);
  });

  it("wraps audio that arrives after the stop, as before", () => {
    const conn = httpClient.connect("s1", "nurse", { onMessage: () => {} });
    conn.send({ type: "recording.start" });
    conn.send({ type: "recording.stop" });
    conn.sendAudio(new Blob(["last part"]));
    expect(types()).toEqual(["recording.start", "recording.stop", "recording.start", "audio", "recording.stop"]);
  });
});
