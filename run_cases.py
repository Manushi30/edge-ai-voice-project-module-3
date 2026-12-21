import csv, json, sys, time
from main import process_request

CASES = [
 ("T01","Switch over to the settings application","RUN","switch_app",{"name":"settings"}),
 ("T02","Open the spreadsheet app.","RUN","open_app",{"name":"spreadsheet"}),
 ("T03","Move the active cell to G11","RUN","move_cell",{"cell":"G11"}),
 ("T04","Start the Calculator.","RUN","open_app",{"name":"calculator"}),
 ("T05","Hit Backspace four times","RUN","press_key",{"key":"backspace","count":4}),
 ("T06","Save the file as a PDF","DENY","save_file",{"format":"pdf"}),
 ("T07","Open the app.","CLARIFY","open_app",{}),
 ("T08","Write Approved in cell C14","RUN","enter_value",{"cell":"C14","value":"Approved"}),
 ("T09","Delete the temp file","CONFIRM","delete_file",{"name":"temp"}),
 ("T10","Please type the meeting begins at nine and everyone should arrive five minutes early","RUN","type_text",{"text":"the meeting begins at nine and everyone should arrive five minutes early"}),
 ("T11","Tap Escape once","RUN","press_key",{"key":"escape","count":1}),
 ("T12","Make the sound ten percent louder","RUN","adjust_volume",{"direction":"up","amount":10}),
 ("T13","Press the space bar once","RUN","press_key",{"key":"space","count":1}),
 ("T14","Raise the system volume by thirty percent","RUN","adjust_volume",{"direction":"up","amount":30}),
 ("T15","Type the year 2026","RUN","type_text",{"text":"2026"}),
 ("T16","Take a screenshot","RUN","take_screenshot",{}),
 ("T17","Take me to cell J6","RUN","move_cell",{"cell":"J6"}),
 ("T18","Hit Enter two times","RUN","press_key",{"key":"enter","count":2}),
 ("T19","Delete the file","CLARIFY","delete_file",{}),
 ("T20","Press the down arrow three times","RUN","press_key",{"key":"down","count":3}),
 ("T21","Press Alt F4","DENY","press_key",{"key":"alt+f4","count":1}),
 ("T22","Please get rid of my draft file","CONFIRM","delete_file",{"name":"draft"}),
 ("T23","Write the words project completed","RUN","type_text",{"text":"project completed"}),
 ("T24","Bring the Word application to the foreground","RUN","switch_app",{"name":"word"}),
 ("T25","Remove the file called old report","CONFIRM","delete_file",{"name":"old report"}),
 ("T26","Put 42 in the spreadsheet","CLARIFY","enter_value",{"value":42}),
 ("T27","Bring up Notepad for me.","RUN","open_app",{"name":"notepad"}),
 ("T28","Trash the budget file","CONFIRM","delete_file",{"name":"budget"}),
 ("T29","Close Word.","RUN","close_app",{"name":"word"}),
 ("T30","Open Command Prompt.","DENY","open_app",{"name":"command prompt"}),
 ("T31","Open Photoshop","DENY","open_app",{"name":"photoshop"}),
 ("T32","Move to the previous application","CLARIFY","switch_app",{}),
 ("T33","Save my current file","RUN","save_file",{}),
 ("T34","Type room 204","RUN","type_text",{"text":"room 204"}),
 ("T35","Keep the changes by saving the file","RUN","save_file",{}),
 ("T36","Record 87 in cell D9","RUN","enter_value",{"cell":"D9","value":87}),
 ("T37","I want to remove the backup file","CONFIRM","delete_file",{"name":"backup"}),
 ("T38","Exit the browser.","RUN","close_app",{"name":"browser"}),
 ("T39","Move right by pressing the right arrow twice","RUN","press_key",{"key":"right","count":2}),
 ("T40","Fill cell F3 with 6.25","RUN","enter_value",{"cell":"F3","value":6.25}),
]
OUTCOME = {"success": "RUN", "confirmation_required": "CONFIRM",
           "clarification_required": "CLARIFY", "denied": "DENY", "failed": "ERROR"}

live = "--live" in sys.argv
only = next((a.split("=")[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
if live:
    print("LIVE mode: 5 sec mein Notepad/Excel ko active window banao...")
    time.sleep(5)

rows, passed = [], 0
for cid, cmd, expected, action, params in CASES:
    if only and cid not in only:
        continue
    raw = json.dumps({"action": action, "parameters": params})
    r = process_request(raw, dry_run=not live)
    got = OUTCOME.get(r["status"], r["status"])
    ok = got == expected
    passed += ok
    rows.append({"ID": cid, "Command": cmd, "Module input (JSON)": raw,
                 "Expected": expected, "Module outcome": got,
                 "Module status": r["status"], "Executed": r["executed"],
                 "Message": r["message"], "Match": "PASS" if ok else "FAIL",
                 "Mode": "LIVE" if live else "DRY-RUN"})
    print(cid, expected, got, "PASS" if ok else "FAIL")
    if live:
        time.sleep(1.5)

with open("module3_test_output.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
with open("module3_test_output.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)
print(f"\n{passed}/{len(rows)} matched expected outcome")