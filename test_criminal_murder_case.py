import time
import json
import requests
import sys

def run_criminal_test():
    prompt = """
State of Maharashtra vs. Rajesh Sharma (Sessions Case No. 412/2024).
Charges Framed: Section 103(1) Bharatiya Nyaya Sanhita (BNS) 2023 / Section 302 IPC (Murder) and Section 238 BNS / Section 201 IPC (Causing disappearance of evidence).
Statutory Status: Offence is Cognizable, Non-Bailable, and triable exclusively by the Court of Session. Punishment is Death or Imprisonment for Life, and fine. Accused has been in judicial custody for 9 months. Regular Bail Application under Section 483 BNSS / Section 439 CrPC is before the Court.

Prosecution Narrative (Negative / Accusatory Case):
The accused allegedly committed the cold-blooded murder of his business partner Vikas in a secluded farmhouse due to an unpaid debt of Rs 50 Lakhs. The Prosecution asserts:
1. Last Seen Theory: Farmhouse security guard saw accused and deceased enter together at 8:00 PM; dead body found at 6:00 AM next morning with skull fractures.
2. Section 23 BSA / Section 27 IEA Disclosure & Recovery: Based on accused's custodial statement, police recovered an iron crowbar with human bloodstains from an open agricultural field adjacent to the highway.
3. Extra-Judicial Confession: Accused allegedly confessed to a village panchayat member 3 days later, expressing regret.
4. Digital CDR / Cell Tower: Accused's phone was latched onto the same cell tower as the farmhouse between 8 PM and 11 PM.
5. Non-Bailable Offence & Punishment: Murder is punishable with Capital Punishment or Life Imprisonment. Under Section 480/483 BNSS, bail must be refused when reasonable grounds exist.

Defence Challenge (Exposing Evidentiary Holes & Flaws in Prosecution):
1. Broken Chain of Circumstantial Evidence: Prosecution relies solely on circumstantial evidence, which completely fails the 5 Golden Principles (Panchsheel) of Sharad Birdhichand Sarda v. State of Maharashtra (1984) 4 SCC 116.
2. Last Seen Time Gap is Fatal: 10-hour gap between 8:00 PM and 6:00 AM. Farmhouse had broken perimeter walls with unrestricted third-party entry (Bodhraj v. State of J&K (2002)).
3. Illegal Recovery under Section 23 BSA / Section 27 IEA: The open field was accessible to the general public, and the panchnama had NO independent local panch witnesses, signed only by two police constables, vitiating the recovery under Subramanya v. State of Karnataka (2022) SCC OnLine SC 1491 and Babu Sahebagouda Rudragoudar (2024).
4. Uncertified Electronic Evidence: Prosecution failed to produce mandatory Section 63 BSA / Section 65B(4) IEA certificate for the CDR and cell tower records, rendering them inadmissible under Arjun Panditrao Khotkar (2020) 7 SCC 1.
5. Extra-Judicial Confession is inherently weak, uncorroborated, and made to an interested person (Sahadevan v. State of T.N. (2012)).
6. Entitlement to Bail: Despite being a non-bailable murder charge, prolonged incarceration (9 months) without direct evidence and with a shattered circumstantial chain warrants regular bail under Section 483 BNSS / Section 439 CrPC.

The Court must evaluate:
- The exact punishment and statutory classification of Section 103 BNS / 302 IPC.
- Whether the offence being non-bailable strictly bars bail when circumstantial links fail.
- Detailed rulings on each evidentiary vulnerability.
"""

    payload = {
        "query": prompt,
        "session_id": f"murder_test_{int(time.time())}",
        "modular": True,
        "elite": True,
        "quality_target": "court_debate_2_0"
    }

    url = "http://127.0.0.1:8000/api/court-debate/stream"
    print(f"[Criminal Test] Sending Murder & Non-Bailable Trial Case to {url}...")
    t0 = time.time()
    
    resp = requests.post(url, json=payload, stream=True, timeout=400)
    if resp.status_code != 200:
        print(f"[Error] HTTP {resp.status_code}: {resp.text}")
        return

    layers = {}
    current_sec = None

    for line in resp.iter_lines(decode_unicode=True):
        if not line or not line.startswith("data: "):
            continue
        try:
            data = json.loads(line[6:])
        except Exception:
            continue

        status = data.get("status")
        if status in ("working", "planning"):
            title = data.get("title") or "Counsel"
            msg = data.get("message") or "Thinking..."
            print(f"  [Podium Active] {title}: {msg}")
        elif status == "complete":
            sec_id = data.get("section_id") or f"l{len(layers)+1}"
            title = data.get("title") or sec_id
            body = data.get("body") or data.get("chunk") or ""
            thought = data.get("thought") or ""
            layers[sec_id] = {
                "title": title,
                "role": data.get("role", ""),
                "body": body,
                "thought": thought
            }
            elapsed = time.time() - t0
            print(f"[{elapsed:6.2f}s] Received {sec_id.upper()}: {title} ({len(body)} chars)")
        elif status == "done" or data.get("level") == "done":
            print(f"\n[Criminal Test] Simulation COMPLETE in {time.time()-t0:.2f}s!")
            break

    with open("c:/Users/LOQ/Downloads/LAW-GPT_new/ground_truth_benchmark/criminal_murder_simulation_raw.json", "w", encoding="utf-8") as f:
        json.dump(layers, f, indent=2, ensure_ascii=False)
    print("[Criminal Test] Saved output to criminal_murder_simulation_raw.json")

if __name__ == "__main__":
    run_criminal_test()
