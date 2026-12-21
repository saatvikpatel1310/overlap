"""Content of the "How to actually get your files" page. build.py turns this into HTML."""
import base64, pathlib, html

HERE = pathlib.Path(__file__).parent

# image number -> (alt text, caption shown when a step has several screenshots)
IMG = {
 1:  ("Instagram's left sidebar with the three-line More icon circled in red.", "Click More"),
 2:  ("The More menu open, with Settings circled in red.", "Choose Settings"),
 3:  ("Instagram settings with Meta Account, under Your account, circled in red.", ""),
 4:  ("The Meta Account menu with Your information and permissions circled in red.", ""),
 5:  ("Your information and permissions page with Export your information circled in red.", ""),
 6:  ("The Export your information box with the blue Create export button circled in red.", ""),
 7:  ("The Choose a profile screen with Instagram circled in red. Threads is listed below it.", ""),
 8:  ("The Choose where to export screen with Export to device circled in red.", ""),
 9:  ("The Confirm your export screen with Customize information, set to All available information, circled in red.", ""),
 10: ("Choose specific info to export, with Clear all circled in red beside Your Instagram activity.", "Your Instagram activity"),
 11: ("The Personal information section with its Clear all link circled in red.", "Personal information"),
 12: ("The Connections and Logged information sections, each with Clear all circled in red.", "Connections and Logged information"),
 13: ("Security and login information, Apps and websites off of Instagram, Preferences and Ads information, each with Clear all circled in red.", "The sections further down"),
 14: ("The Connections section with every box empty. The checkbox beside Followers and following is circled in red.", "Tick Followers and following"),
 15: ("Followers and following is now ticked, and the Save button is circled in red.", "Then click Save"),
 16: ("The Confirm your export screen with Date range, currently set to Last year, circled in red.", "Click Date range"),
 17: ("The Date range options with Last year selected and the All time option circled in red.", "Pick All time"),
 18: ("All time is selected, and the Save button is circled in red.", "Click Save"),
 19: ("The Confirm your export screen showing Followers and following, All time and HTML, with Start export circled in red.", ""),
 20: ("Export your information showing a Requested export that is still being prepared.", "While it's being prepared, it says Requested"),
 21: ("Available downloads with the Download button circled in red.", "When it's ready, click Download"),
 22: ("The Downloads folder in File Explorer with the Instagram zip file in it.", "The zip file in Downloads"),
 23: ("The Extract Compressed (Zipped) Folders window with the Extract button circled in red.", "Extract all, then Extract"),
 24: ("Downloads now shows a regular folder with the same name beside the zip file.", "The unzipped folder"),
 25: ("Overlap's home page with the Choose files button circled in red, and the two circles circled too, with the word OR between them.", ""),
 26: ("A file window open on Downloads, with the instagram folder circled in red.", ""),
 27: ("Inside the instagram folder: start_here, connections and files. The connections folder is circled in red.", ""),
 28: ("Inside connections, with the followers_and_following folder circled in red.", ""),
 29: ("The file window listing followers_1 and following, both selected and circled in red, with the Open button circled in red.", ""),
 30: ("Overlap with both circles filled in and your counts showing. Blue boxes cover the numbers.", ""),
}


# A step is (title, body html, [image numbers], optional note). Parts are (colour, title, intro, [steps]).
COMPUTER = [
 ("var(--rasp)", "On Instagram: ask for your data",
  "Do this on a computer, in a browser at instagram.com. Instagram itself recommends downloading the file on a desktop.",
  [
   ("Open Settings",
    "Click the three-line <b>More</b> icon at the bottom of the left sidebar, then choose <b>Settings</b>.", [1, 2], None),
   ("Open Meta Account",
    "At the top of Settings, under <b>Your account</b>, click <b>Meta Account</b>.", [3], None),
   ("Go to Your information and permissions",
    "In the menu on the left, click <b>Your information and permissions</b>.", [4], None),
   ("Click Export your information",
    "It’s the first row on the page.", [5], None),
   ("Click Create export",
    "In the box that opens, click the blue <b>Create export</b> button.", [6], None),
   ("Choose your Instagram profile",
    "Under <b>Profiles</b>, click <b>Instagram</b>.", [7], "If Threads is listed too, leave it alone."),
   ("Export to your device",
    "Under <b>Choose where to export</b>, click <b>Export to device</b>.", [8], None),
   ("Open Customize information",
    "It says <b>All available information</b>. Click it, so you only export what Overlap needs.", [9], None),
   ("Clear everything first",
    "Every section starts fully ticked. Click <b>Clear all</b> at the top right of each one, and keep scrolling to the bottom so you don’t miss any.",
    [10, 11, 12, 13], "That includes Your Instagram activity, Personal information, Connections and the rest."),
   ("Tick Followers and following",
    "Scroll to <b>Connections</b> and tick <b>Followers and following</b>. Leave <b>Contacts</b> empty. Then click <b>Save</b>.", [14, 15], None),
   ("Set the date range to All time",
    "Back on <b>Confirm your export</b>, it should now say <b>Customize information: Followers and following</b>. Click <b>Date range</b>. It starts on <b>Last year</b>, so switch to <b>All time</b> to get complete lists, then click <b>Save</b>.",
    [16, 17, 18], "Instagram warns that All time may take longer to export. That’s fine."),
   ("Start the export",
    "Check that the summary says <b>Followers and following</b>, <b>All time</b> and <b>HTML</b>. Then click <b>Start export</b>.", [19],
    "If Format says JSON instead, that works too. Overlap reads both."),
   ("Wait, then download",
    "Instagram prepares the file and tells you when it’s ready, usually by email. Open <b>Export your information</b> again the same way (steps 1 to 4). Under <b>Available downloads</b>, click <b>Download</b>.",
    [20, 21], "You have four days to download it."),
  ]),
 ("var(--blue)", "In Overlap: add your download",
  "You don’t need to unzip anything. Overlap opens the zip itself and finds your two lists inside.",
  [
   ("Find the zip",
    "Open your <b>Downloads</b> folder and look for a zip file whose name starts with <b>instagram-</b>. Leave it zipped.", [22], None),
   ("Drop it into Overlap",
    "On Overlap’s home page, drag the zip onto the two circles, or click <b>Choose files</b> and pick it.", [25],
    "Overlap also takes the two loose files, or the unzipped folder, if you’d rather."),
   ("That’s it",
    "Overlap fills in both circles and shows your counts. Click a part of the diagram to jump to its list, or download both PDFs.", [30], None),
  ]),
 ("var(--ink)", "Prefer to unzip it yourself?",
  "Optional. Use this if you’d like to pick the two files by hand, or if your browser can’t open the zip.",
  [
   ("Unzip the download",
    "Select the zip in <b>Downloads</b>, click <b>Extract all</b>, then <b>Extract</b>. A normal folder with the same name appears next to it.",
    [23, 24], "Those are the Windows buttons. On a Mac, double-click the zip. You can also drag the unzipped folder onto Overlap and skip the rest."),
   ("Open the unzipped folder",
    "Click <b>Choose files</b> on Overlap. In the file window, go to <b>Downloads</b> and double-click the <b>instagram-</b> folder you just unzipped.", [26], None),
   ("Open connections",
    "Inside, double-click <b>connections</b>.", [27], None),
   ("Open followers_and_following",
    "Double-click <b>followers_and_following</b>.", [28], None),
   ("Pick the two files",
    "Select <b>followers_1</b> and <b>following</b>: click one, hold <b>Ctrl</b> (<b>Cmd</b> on a Mac) and click the other. Then click <b>Open</b>. Ignore the other files in the folder.",
    [29], "If you also see followers_2 and so on, select those too."),
  ]),
]

def _phone(os_):
    ios = os_ == 'iphone'
    browser = 'Safari' if ios else 'Chrome'
    return [
     ("var(--rasp)", "In the Instagram app: ask for your data",
      "Use the Instagram app on your phone. You don’t need a computer.",
      [
       ("Open your profile", "Tap your profile picture at the bottom right.", [], None),
       ("Open the menu", "Tap the three-line menu at the top right. If you see <b>Settings and activity</b>, tap that.", [], None),
       ("Tap Accounts Center", "It’s near the top, under <b>Your account</b>.", [], None),
       ("Tap Your information and permissions", "It’s in the list of Accounts Center options.", [], None),
       ("Tap Export your information", "It’s the first item on the page. It opens in a browser window inside the app.", [], None),
       ("Tap Create export", "Tap the blue <b>Create export</b> button.", [], None),
       ("Choose Instagram, then Export to device",
        "Under <b>Profiles</b>, tap <b>Instagram</b>. Then tap <b>Export to device</b>.", [], "If Threads is listed too, leave it alone."),
       ("Choose only Followers and following",
        "Tap <b>Customize information</b>. Every section starts ticked, so tap <b>Clear all</b> in each section as you scroll. Then tick <b>Followers and following</b> under <b>Connections</b> and tap <b>Save</b>.", [], None),
       ("Set the date range to All time",
        "Tap <b>Date range</b>, choose <b>All time</b>, then tap <b>Save</b>. Check that Format says <b>HTML</b>.", [], "If Format says JSON instead, that works too. Overlap reads both."),
       ("Start the export",
        "Tap <b>Start export</b>.", [], "Instagram may ask you to confirm your password. Only type it on Instagram’s own screen, never on another site."),
      ]),
     ("var(--ink)", "Download the zip",
      "Instagram tells you when your file is ready, usually by email.",
      [
       ("Wait for it",
        "Open the email from Instagram and tap its link. Or repeat the first five steps: when the file is ready, it appears under <b>Available downloads</b>.", [], "You have four days to download it."),
       ("Download the zip",
        (f"Tap <b>Download</b>. If nothing downloads inside Instagram, open the same link in <b>{browser}</b> instead. Tap <b>Download</b> if {browser} asks. The zip is saved in the <b>Files</b> app, in <b>Downloads</b>. Leave it zipped."
         if ios else
         f"Tap <b>Download</b>. If nothing downloads inside Instagram, open the same link in <b>{browser}</b> instead. The zip is saved in your <b>Downloads</b> folder. Leave it zipped."), [], None),
      ]),
     ("var(--blue)", "Add it to Overlap",
      "Open Overlap in your phone’s browser.",
      [
       ("Choose the zip",
        ("Tap <b>Choose files</b>. In the Files sheet that opens, tap <b>Browse</b> at the bottom, then <b>Downloads</b>, then the <b>instagram-</b> zip."
         if ios else
         "Tap <b>Choose files</b>. If you don’t see the zip, tap the menu icon (three lines) and choose <b>Downloads</b>. Then tap the <b>instagram-</b> zip."),
        [], ("If you don’t see Downloads, look under iCloud Drive or On My iPhone." if ios else None)),
       ("See your results",
        "Overlap reads the zip on your phone and nothing is uploaded. Tap a part of the diagram to jump to its list, or tap <b>Download both PDFs</b>.", [], None),
      ]),
    ]

PHONE = {'iphone': _phone('iphone'), 'android': _phone('android')}

PANELS = [
 # id, tab label, step-id prefix, parts, intro sentence ({n} = number of steps)
 ('computer', 'Computer', '', COMPUTER,
  "Instagram hides the export a few menus deep. Follow along: {n} short steps, a screenshot for each, and you end up with your two lists in Overlap."),
 ('iphone', 'iPhone & iPad', 'ip-', PHONE['iphone'],
  "Instagram hides the export a few menus deep. Follow along: {n} short steps in the Instagram app, then one zip file to add to Overlap."),
 ('android', 'Android', 'an-', PHONE['android'],
  "Instagram hides the export a few menus deep. Follow along: {n} short steps in the Instagram app, then one zip file to add to Overlap."),
]


def _img(n):
    b64 = base64.b64encode((HERE / 'guide' / f'{n:02d}.webp').read_bytes()).decode()
    alt = html.escape(IMG[n][0], quote=True)
    return (f'<img src="data:image/webp;base64,{b64}" width="1920" height="902" alt="{alt}" '
            f'loading="lazy" decoding="async">')


def render_panel(pid, label, pre, parts, intro):
    total = sum(len(p[3]) for p in parts)
    out, n, toc = [], 0, []
    for pi, (color, title, pintro, steps) in enumerate(parts, 1):
        first = n + 1
        out.append(f'<div class="part" id="{pre}part-{pi}" role="group" style="--pc:{color}" aria-labelledby="{pre}ph-{pi}">')
        out.append(f'<div class="part-head"><h2 id="{pre}ph-{pi}"><span class="pdot" aria-hidden="true"></span>{html.escape(title)}</h2>'
                   f'<p>{pintro}</p></div><ol class="steps" role="list">')
        for (st, body, imgs, note) in steps:
            n += 1
            multi = len(imgs) > 1
            figs = []
            for i in imgs:
                cap = f'<figcaption>{html.escape(IMG[i][1])}</figcaption>' if multi and IMG[i][1] else ''
                figs.append(f'<figure class="shot"><div class="pic">{_img(i)}</div>{cap}</figure>')
            note_html = f'<p class="note">{note}</p>' if note else ''
            shots = f'<div class="shots">{"".join(figs)}</div>' if figs else ''
            cls = 'step' if figs else 'step noimg'
            out.append(
                f'<li class="{cls}" id="{pre}step-{n}"><div class="txt"><span class="n" aria-hidden="true">{n}</span>'
                f'<h3><span class="sr">Step {n}: </span>{html.escape(st)}</h3><p>{body}</p>{note_html}</div>{shots}</li>')
        out.append('</ol></div>')
        toc.append((pi, title, first, n, color))
    rows = []
    for pi, title, a, b, color in toc:
        meta = f'Step {a}' if a == b else f'Steps {a} to {b}'
        rows.append(f'<li style="--pc:{color}"><button type="button" class="tocrow" data-go="{pre}part-{pi}">'
                    f'<span class="pdot" aria-hidden="true"></span><span class="tt">{html.escape(title)}</span>'
                    f'<span class="tm">{meta}</span></button></li>')
    lede = intro.replace('{n}', str(total))
    fine = ('The blue boxes in the screenshots cover personal details. Click any screenshot to enlarge it. '
            if pid == 'computer' else
            'Menus change now and then, so names may differ slightly. The Computer tab has screenshots of the same screens. ')
    fine += 'Overlap never asks for your Instagram password.'
    hidden = '' if pid == 'computer' else ' hidden'
    panel = (f'<div role="tabpanel" class="gpanel" id="panel-{pid}" aria-labelledby="tab-{pid}" data-count="{total}"{hidden}>'
             f'<div class="g-intro"><div><p class="lede">{lede}</p><p class="fine">{fine}</p></div>'
             f'<nav aria-label="Parts of the {html.escape(label)} guide"><ul class="toc">{"".join(rows)}</ul></nav></div>{"".join(out)}</div>')
    return total, panel


def render():
    tabs, panels = [], []
    for i, (pid, label, pre, parts, intro) in enumerate(PANELS):
        total, panel = render_panel(pid, label, pre, parts, intro)
        panels.append(panel)
        sel = 'true' if i == 0 else 'false'
        tabs.append(f'<button type="button" role="tab" class="gtab" id="tab-{pid}" data-tab="{pid}" aria-controls="panel-{pid}" '
                    f'aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{html.escape(label)}</button>')
    return ''.join(tabs), ''.join(panels)
