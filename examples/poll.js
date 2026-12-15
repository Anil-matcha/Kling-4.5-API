// Node 18+ : MUAPI_API_KEY=... [KLING_MODEL=kling-4.5] node examples/poll.js
const BASE = "https://api.muapi.ai/api/v1";
const MODEL = process.env.KLING_MODEL || "kling-4.5";
const headers = { "x-api-key": process.env.MUAPI_API_KEY, "Content-Type": "application/json" };

async function main() {
  const submit = await fetch(`${BASE}/${MODEL}-text-to-video`, {
    method: "POST",
    headers,
    body: JSON.stringify({
      prompt: "A lone astronaut walking through a field of bioluminescent flowers, slow dolly in",
      aspect_ratio: "16:9",
      resolution: "1080p",
      duration: 10,
    }),
  });
  if (!submit.ok) throw new Error(`Submit failed: ${submit.status}`);
  const { request_id } = await submit.json();

  for (;;) {
    const res = await fetch(`${BASE}/predictions/${request_id}/result`, { headers });
    const result = await res.json();
    if (["completed", "success"].includes(result.status)) return console.log(result);
    if (["failed", "cancelled"].includes(result.status)) throw new Error(JSON.stringify(result));
    await new Promise((r) => setTimeout(r, 5000));
  }
}

main();
