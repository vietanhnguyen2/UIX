"""Definitions of the six user flows (F01-F06) and three HTA diagrams."""
from diagrams import Flow, hta_svg, legend_svg


def f01():
    f = Flow(1110, 600)
    f.term("st", 55, 80, "Start of night shift", kind="start", w=96, h=40)
    f.screen("signin", 185, 80, "Sign in / Lock screen", proposed=True, sub="shared tablet")
    f.decision("dname", 345, 80, "Own name in status bar?")
    f.screen("ward", 505, 80, "Ward overview", sub="12 bed cards")
    f.screen("bed", 660, 80, "Bed detail", sub="patient banner + history")
    f.decision("dmatch", 820, 80, "Name, ID, admission match wristband?", w=146)
    f.screen("form", 990, 80, "Record vital signs", sub="keypad, 6 fields")
    f.edge("st", "signin")
    f.edge("signin", "dname", label="Signs in (T10)", at=(264, 104), lab_n=10)
    f.edge("dname", "ward", label="Yes")
    f.edge("dname", "signin", "b", "b", via=[(345, 150), (185, 150)],
           label="No: sign out and sign in again", at=(265, 150), lab_n=34)
    f.edge("ward", "bed", label="Taps Bed 05", at=(582, 58), lab_n=8)
    f.edge("bed", "dmatch")
    f.edge("dmatch", "form", label="Yes: Record", at=(908, 60), lab_n=8)
    f.edge("dmatch", "ward", "t", "t", via=[(820, 22), (505, 22)],
           label="No: wrong bed (B2 #10) - go back", at=(662, 22), lab_n=40)

    f.decision("dvalid", 990, 270, "All six fields valid?")
    f.edge("form", "dvalid", "b", "t", label="Enters values (auto-advance)", at=(982, 175), lab_n=16, lab_anchor="end")
    f.edge("dvalid", "form", "r", "r", via=[(1085, 270), (1085, 80)],
           label="No: field highlighted, other values kept", at=(1040, 190), lab_n=14)
    f.decision("dabn", 810, 270, "Any value outside alert limits?")
    f.edge("dvalid", "dabn", "l", "r", label="Yes: taps Save")
    f.screen("conf", 630, 270, "Abnormal confirm dialog", sub="Go back and edit / Values are correct")
    f.edge("dabn", "conf", "l", "r", label="Yes")
    f.decision("dsusp", 450, 270, "Reading consistent with patient?")
    f.edge("conf", "dsusp", "l", "r")
    f.term("lnf03", 450, 395, "Go to F03 remeasure", kind="link", w=130)
    f.edge("dsusp", "lnf03", "b", "t", label="No: suspected artefact", at=(450, 345))
    f.screen("flag", 255, 270, "Bed detail", sub="silent visual flag on value")
    f.edge("dsusp", "flag", "l", "r", label="Yes: Values are correct - Save", lab_n=16, at=(353, 250))

    f.decision("dsrv", 630, 470, "Server confirmed?")
    f.edge("dabn", "dsrv", "b", "t", label="No", at=(800, 362))
    f.edge("flag", "dsrv", "b", "l", label="Saved; nurse follows ward escalation", at=(255, 470), lab_n=22)
    f.screen("toast", 830, 470, "Saved toast + Undo", status="Shared", sub="'Observation saved - Bed 05'")
    f.edge("dsrv", "toast", "r", "l", label="Yes")
    f.term("end", 1015, 470, "Reading shared with physicians", kind="end", w=130, h=44)
    f.edge("toast", "end")
    f.term("lnf02", 630, 568, "Go to F02 (offline)", kind="link", w=130)
    f.edge("dsrv", "lnf02", "b", "t", label="No")
    f.note(150, 545, "Environment: gloves + gel, dim room, no sound. Every state is shown as text + icon, "
                     "never by sound or colour alone.", n=46, anchor="middle")
    return f.svg()


def f02():
    f = Flow(1110, 490)
    f.term("st", 62, 80, "Huong is called away mid-entry", kind="start", w=110, h=48)
    f.screen("form", 205, 80, "Record vital signs", status="Draft", sub="3 of 6 fields done")
    f.screen("lock", 370, 80, "Lock screen", proposed=True, sub="auto-lock when idle")
    f.decision("dwho", 535, 80, "Who signs in?")
    f.screen("resume", 705, 80, "Resume draft banner", proposed=True, sub="author, bed, time")
    f.decision("dctx", 870, 80, "Same patient and admission?")
    f.screen("restored", 1035, 80, "Record vital signs", sub="completed fields marked")
    f.edge("st", "form")
    f.edge("form", "lock", label="Device idle", at=(287, 60), lab_n=8)
    f.edge("lock", "dwho")
    f.edge("dwho", "resume", label="Huong (T10)", at=(622, 60), lab_n=8)
    f.screen("other", 535, 215, "Ward overview", sub="other nurse: Huong's draft hidden")
    f.edge("dwho", "other", "b", "t", label="Another nurse", at=(535, 150))
    f.edge("resume", "dctx", label="Opens draft", at=(787, 60), lab_n=8)
    f.term("lnt01", 870, 205, "Verify patient again (T01)", kind="link", w=140)
    f.edge("dctx", "lnt01", "b", "t", label="No: bed reassigned", at=(870, 150))
    f.edge("dctx", "restored", label="Yes")

    f.decision("dsrv", 1035, 300, "Server confirmed after Save?", w=140)
    f.edge("restored", "dsrv", "b", "t", label="Completes fields, taps Save", at=(1035, 190), lab_n=16)
    f.term("ok", 1035, 425, "Shared - visible to physicians", kind="end", w=130, h=44)
    f.edge("dsrv", "ok", "b", "t", label="Yes")
    f.decision("dlocal", 855, 300, "Stored securely on device?")
    f.edge("dsrv", "dlocal", "l", "r", label="No")
    f.term("err", 855, 425, "Error: values kept, retry Save", kind="error", w=136, h=44)
    f.edge("dlocal", "err", "b", "t", label="No")
    f.screen("pend", 680, 300, "Bed detail", status="Pending sync", sub="'Pending sync' label")
    f.edge("dlocal", "pend", "l", "r", label="Yes")
    f.decision("dnet", 515, 300, "Wi-Fi back?")
    f.edge("pend", "dnet", "l", "r")
    f.screen("sync", 515, 440, "Sync status", proposed=True, sub="IT (Khoi) checks the queue")
    f.edge("dnet", "sync", "b", "t", label="No, still pending", at=(515, 372))
    f.decision("dadm", 345, 300, "Admission still valid?")
    f.edge("dnet", "dadm", "l", "r", label="Yes: resend same record ID", lab_n=14, at=(430, 326))
    f.term("held", 345, 440, "Held for review; Huong asked to verify", kind="error", w=150, h=48)
    f.edge("dadm", "held", "b", "t", label="No")
    f.screen("shared", 175, 300, "Bed detail", status="Shared", sub="one record, no duplicate")
    f.edge("dadm", "shared", "l", "r", label="Yes")
    f.note(175, 430, "Until 'Shared', other devices only show 'no shared reading yet' - never "
                     "'normal' or 'done'.", n=34)
    return f.svg()


def f03():
    f = Flow(1110, 470)
    f.term("st", 70, 90, "Long at Bed 05 (next to Bed 06)", kind="start", w=122, h=48)
    f.screen("bed", 225, 90, "Bed detail", sub="name, ID, admission")
    f.decision("dmatch", 390, 90, "Matches wristband?")
    f.term("back", 390, 215, "Back to Ward overview (T01)", kind="link", w=150)
    f.screen("form", 555, 90, "Record vital signs", sub="SpO2 82 % typed")
    f.screen("conf", 720, 90, "Abnormal confirm dialog", sub="SpO2 below limit")
    f.decision("dcons", 895, 90, "Consistent with patient's condition?", w=150, h=84)
    f.term("lnf04", 1045, 90, "Save with flag, go to F04", kind="link", w=112, h=48)
    f.edge("st", "bed")
    f.edge("bed", "dmatch")
    f.edge("dmatch", "form", label="Yes")
    f.edge("dmatch", "back", "b", "t", label="No", at=(390, 160))
    f.edge("form", "conf", label="Save")
    f.edge("conf", "dcons")
    f.edge("dcons", "lnf04", label="Yes (M1)", at=(985, 70))

    f.screen("label", 895, 290, "Mark source and suspicion", proposed=True,
             sub="monitor; patient talking, probe loose")
    f.edge("dcons", "label", "b", "t", label="No (M2): patient alert and talking", at=(895, 190), lab_n=20)
    f.screen("rem", 715, 290, "Remeasure", proposed=True, sub="linked to original reading")
    f.edge("label", "rem", "l", "r", label="Original saved with label", lab_n=14, at=(805, 318))
    f.decision("drep", 535, 290, "Repeat value abnormal?")
    f.edge("rem", "drep", "l", "r", label="Rechecks probe, enters repeat + time", lab_n=14, at=(625, 326))
    f.term("lnf04b", 535, 420, "Both saved, flag stays: report, go to F04", kind="link", w=170, h=44)
    f.edge("drep", "lnf04b", "b", "t", label="Yes", at=(535, 362))
    f.screen("hist", 345, 290, "Observation history", status="Shared", sub="82 % (suspected) - 96 % (repeat)")
    f.edge("drep", "hist", "l", "r", label="No")
    f.term("end", 165, 290, "Both readings traceable for Trung", kind="end", w=140, h=44)
    f.edge("hist", "end", "l", "r")
    f.note(780, 425, "Selection rule (GOMS): abnormal AND inconsistent with the observed patient -> M2 "
                     "recheck; otherwise M1 accept. The app records source and links; it never decides "
                     "which value is true or deletes the original.", n=60)
    return f.svg()


def f04():
    f = Flow(1110, 500)
    f.term("st", 60, 90, "Trung starts review", kind="start", w=100, h=44)
    f.screen("signin", 200, 90, "Sign in", proposed=True, sub="physician: view only")
    f.screen("ward", 360, 90, "Ward overview", sub="flag on Bed 05")
    f.screen("alerts", 525, 90, "Alerts queue", sub="Bed 05 - SpO2 82 % - 02:10")
    f.screen("obs", 695, 90, "Observation detail", proposed=True, sub="value, measured time, author, source")
    f.decision("drem", 870, 90, "Remeasurement linked?")
    f.screen("pair", 1035, 90, "Original + repeat", proposed=True, sub="shown side by side")
    f.edge("st", "signin")
    f.edge("signin", "ward")
    f.edge("ward", "alerts", label="Opens alerts")
    f.edge("alerts", "obs", label="Selects alert")
    f.edge("obs", "drem")
    f.edge("drem", "pair", label="Yes")

    f.screen("trend", 870, 290, "Trend chart", proposed=True, sub="SpO2, last 24 h, exact times")
    f.edge("drem", "trend", "b", "t", label="No", at=(870, 175))
    f.edge("pair", "trend", "b", "r", label="Opens trend", at=(1035, 230))
    f.decision("dgap", 690, 290, "Gap or old data in range?")
    f.edge("trend", "dgap", "l", "r")
    f.screen("gap", 690, 430, "Trend chart", proposed=True, sub="gap drawn as gap, not joined")
    f.edge("dgap", "gap", "b", "t", label="Yes", at=(690, 360))
    f.decision("dack", 500, 290, "Acknowledge alert now?")
    f.edge("dgap", "dack", "l", "r", label="No: compares 2+ points", lab_n=14, at=(595, 270))
    f.edge("gap", "dack", "l", "b", label="Compares available points", at=(560, 430), lab_n=16)
    f.term("open", 500, 185, "Alert stays open for others", kind="link", w=140)
    f.edge("dack", "open", "t", "b", label="Not yet", at=(500, 222))
    f.screen("acked", 320, 290, "Alerts queue", sub="'Acknowledged' (seen, not resolved)")
    f.edge("dack", "acked", "l", "r", label="Yes")
    f.term("end", 135, 290, "Trung decides clinically (outside the app)", kind="end", w=150, h=48)
    f.edge("acked", "end", "l", "r")
    f.note(250, 430, "Only Shared observations appear here. A reading still pending on a nurse's tablet "
                     "is not visible; the app never implies 'no reading' means 'normal'.", n=44)
    return f.svg()


def f05():
    f = Flow(1110, 470)
    f.term("st", 68, 90, "End of shift, before handover", kind="start", w=112, h=48)
    f.screen("signin", 215, 90, "Sign in", proposed=True, sub="head nurse")
    f.screen("ward", 375, 90, "Ward overview", sub="12 beds")
    f.screen("comp", 545, 90, "Shift completeness", proposed=True, sub="12 beds x expected times")
    f.decision("dany", 730, 90, "Any bed missing, overdue or not shared?", w=152, h=86)
    f.decision("dpaper", 915, 90, "Paper check needed?")
    f.term("end", 1050, 90, "Handover list ready", kind="end", w=104, h=44)
    f.edge("st", "signin")
    f.edge("signin", "ward")
    f.edge("ward", "comp", label="Opens shift view", at=(460, 56), lab_n=10)
    f.edge("comp", "dany")
    f.edge("dany", "dpaper", label="No")
    f.edge("dpaper", "end", label="No")

    f.screen("bed", 730, 280, "Bed detail", sub="last measured time, author, state")
    f.edge("dany", "bed", "b", "t", label="Yes: opens flagged bed", at=(730, 180))
    f.decision("dstate", 550, 280, "Reading pending on a nurse's tablet?", w=150, h=84)
    f.edge("bed", "dstate", "l", "r")
    f.term("ask", 550, 410, "'Not yet shared' - ask nurse to reconnect", kind="link", w=170, h=44)
    f.edge("dstate", "ask", "b", "t", label="Yes", at=(550, 345))
    f.screen("note", 365, 280, "Handover note", proposed=True, sub="neutral wording, no blame")
    f.edge("dstate", "note", "l", "r", label="No: missing")
    f.edge("note", "comp", "t", "b", via=[(365, 185), (545, 185)], label="Next flagged bed",
           at=(455, 185))
    f.screen("export", 915, 280, "Paper export preview", proposed=True, sub="approved template only")
    f.edge("dpaper", "export", "b", "t", label="Yes (optional)", at=(915, 180))
    f.term("end2", 915, 410, "Export + handover list", kind="end", w=130, h=44)
    f.edge("export", "end2", "b", "t")
    f.note(175, 300, "Loan sees the whole ward first (B2 #16) and opens detail only for flagged beds. "
                     "States distinguish missing, overdue and pending.", n=30)
    return f.svg()


def f06():
    f = Flow(1110, 470)
    f.term("st", 75, 90, "Long spots a typo in a shared record", kind="start", w=126, h=48)
    f.screen("hist", 235, 90, "Observation history", sub="Bed 06: HR 18 (should be 81)")
    f.decision("dundo", 405, 90, "Just saved, Undo still shown?", w=144)
    f.screen("req", 580, 90, "Amendment request", proposed=True, sub="corrected value + reason")
    f.decision("dcomp", 750, 90, "Value and reason complete?")
    f.screen("pend", 925, 90, "Request status", proposed=True, sub="original shown as 'amendment pending'")
    f.edge("st", "hist")
    f.edge("hist", "dundo", label="Selects reading")
    f.edge("dundo", "req", label="No")
    f.edge("req", "dcomp", label="Submits")
    f.edge("dcomp", "req", "t", "t", via=[(750, 22), (580, 22)], label="No: missing field highlighted",
           at=(665, 22), lab_n=34)
    f.edge("dcomp", "pend", label="Yes")
    f.screen("undo", 405, 260, "Saved toast", sub="Undo")
    f.edge("dundo", "undo", "b", "t", label="Yes", at=(405, 170))
    f.term("withdrawn", 405, 390, "Own reading withdrawn, re-enter", kind="end", w=140, h=44)
    f.edge("undo", "withdrawn", "b", "t")

    f.decision("dappr", 925, 260, "Authorized approver decides")
    f.edge("pend", "dappr", "b", "t", label="Request queued", at=(925, 170))
    f.screen("amended", 745, 260, "Observation history", status="Shared", sub="amended value; original in audit trail")
    f.edge("dappr", "amended", "l", "r", label="Approved")
    f.term("end", 570, 260, "Corrected and traceable", kind="end", w=120, h=44)
    f.edge("amended", "end", "l", "r")
    f.screen("rej", 925, 400, "Request status", proposed=True, sub="rejected, with reason")
    f.edge("dappr", "rej", "b", "t", label="Rejected")
    f.term("end2", 745, 400, "Long reads reason; may resubmit", kind="end", w=140, h=44)
    f.edge("rej", "end2", "l", "r")
    f.note(190, 300, "Wording is neutral ('amended', 'reason'), never 'error by ...' (B2 #17). Who approves, "
                     "and when the amendment takes effect, are open questions for the client.", n=34)
    return f.svg()


HTA_T02 = ("0", "Record routine vital signs",
           "plan 0: 1-2-3-4; invalid field: redo it",
           [("1", "Check patient banner and measured time", None, []),
            ("2", "Enter six values", "plan 2: 2.1 to 2.6, fixed order",
             [("2.1", "Systolic (mmHg)", None, []), ("2.2", "Diastolic (mmHg)", None, []),
              ("2.3", "Heart rate (bpm)", None, []), ("2.4", "Resp. rate (/min)", None, []),
              ("2.5", "SpO2 (%)", None, []), ("2.6", "Temperature (C)", None, [])]),
            ("3", "Review and save", "plan 3: 3.1-3.2; if abnormal 3.3",
             [("3.1", "Compare values with source", None, []),
              ("3.2", "Tap Save observation", None, []),
              ("3.3", "Confirm abnormal values", None, [])]),
            ("4", "Read save feedback", None, [])])

HTA_T04 = ("0", "Save and confirm sharing",
           "plan 0: 1-2; not Shared: 3; online: 4",
           [("1", "Tap Save observation", None, []),
            ("2", "Read save state", "plan 2: 2.1; if none 2.2",
             [("2.1", "Look for 'Shared'", None, []), ("2.2", "Look for 'Pending sync'", None, [])]),
            ("3", "Handle unsaved entry", "plan 3: 3.1-3.2",
             [("3.1", "Read error (values kept)", None, []), ("3.2", "Retry Save", None, [])]),
            ("4", "Confirm synchronisation", "plan 4: 4.1-4.2; conflict 4.3; stuck 4.4",
             [("4.1", "Reconnect (automatic)", None, []), ("4.2", "Check 'Shared' label", None, []),
              ("4.3", "Re-verify admission", None, []), ("4.4", "Ask IT to check queue", None, [])])])

HTA_T08 = ("0", "Review ward completeness",
           "plan 0: 1-2-3; each flagged bed 4; then 5",
           [("1", "Open ward overview", None, []),
            ("2", "Select shift window", None, []),
            ("3", "Scan completeness", "plan 3: any order",
             [("3.1", "Spot missing or overdue", None, []), ("3.2", "Spot not yet shared", None, [])]),
            ("4", "Inspect flagged bed", "plan 4: 4.1-4.2; missing 4.3",
             [("4.1", "Open bed detail", None, []), ("4.2", "Read last time and author", None, []),
              ("4.3", "Ask nurse / write handover note", None, [])]),
            ("5", "Prepare handover", "plan 5: 5.1; if needed 5.2",
             [("5.1", "Confirm handover list", None, []), ("5.2", "Export for paper check", None, [])])])


def all_svgs():
    return {
        "LEGEND": legend_svg(),
        "F01": f01(), "F02": f02(), "F03": f03(), "F04": f04(), "F05": f05(), "F06": f06(),
        "HTA_T02": hta_svg(HTA_T02), "HTA_T04": hta_svg(HTA_T04), "HTA_T08": hta_svg(HTA_T08),
    }
