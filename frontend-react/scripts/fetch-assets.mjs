// Downloads the icons and map from Figma. Links expire 7 days after 23 Dec 2026.
import { mkdir, writeFile } from "node:fs/promises";
const base = "https://www.figma.com/api/mcp/asset/";
const assets = {
  "shield": "deb0059a-9bbe-460c-a7b4-061edb9805d4/664d359438dffc76",
  "moon": "deb0059a-9bbe-460c-a7b4-061edb9805d4/bcef3ae047e51c8d",
  "exit": "deb0059a-9bbe-460c-a7b4-061edb9805d4/798877dcbae93cbc",
  "grid": "deb0059a-9bbe-460c-a7b4-061edb9805d4/832096e84abae9f5",
  "users": "deb0059a-9bbe-460c-a7b4-061edb9805d4/ba8069e0e5a54631",
  "clock": "deb0059a-9bbe-460c-a7b4-061edb9805d4/ff80c751614dbd04",
  "pin": "deb0059a-9bbe-460c-a7b4-061edb9805d4/76febacc5f333831",
  "map": "deb0059a-9bbe-460c-a7b4-061edb9805d4/0be4324ef18badf6",
  "lock": "deb0059a-9bbe-460c-a7b4-061edb9805d4/43a844eb701a09c5",
  "plus": "deb0059a-9bbe-460c-a7b4-061edb9805d4/77cbf0fcc837a806",
  "phone": "deb0059a-9bbe-460c-a7b4-061edb9805d4/cc218c631e0f9bd3",
  "map-dark": "ea11d618-26ea-4604-8152-f5a7dbe73b94/eca49ad2037d8e91",
  "sun": "fa6fb643-62d5-4704-9c30-19b32ade5841/959e0b27890d06c9",
  "arrow": "18b0d116-fd11-4e41-80da-a65fab5399f3/6ac7ee6912081f2e",
  "trail": "1b9db952-545b-4fb7-bde3-479f4b0bd139/29de4054b0fbf2b1",
};
await mkdir("public/assets", { recursive: true });
for (const [name, path] of Object.entries(assets)) {
  const res = await fetch(base + path + ".svg");
  if (!res.ok) throw new Error(`${name}: ${res.status}`);
  await writeFile(`public/assets/${name}.svg`, await res.text());
  console.log("saved", name);
}
