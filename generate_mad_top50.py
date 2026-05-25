from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from datetime import date

items = [
    {
        "q": "What is Android and why is it preferred for mobile app development?",
        "a": [
            "Android is a Linux-based mobile OS maintained by Google and OHA.",
            "It is open-source (AOSP), highly customizable, and has a large app ecosystem.",
            "It supports rapid development through Android Studio, SDK, emulator, and testing tools.",
        ],
        "type": "Theory",
    },
    {
        "q": "Explain OHA and its purpose in Android growth.",
        "a": [
            "OHA stands for Open Handset Alliance.",
            "It is a consortium of companies that collaborate on open mobile standards.",
            "Its purpose is to accelerate innovation and compatibility in Android devices.",
        ],
        "type": "Theory",
    },
    {
        "q": "Differentiate Dalvik VM and ART.",
        "a": [
            "Dalvik used JIT compilation (runtime heavy).",
            "ART uses AOT/JIT hybrid, improving startup and runtime performance.",
            "ART gives better memory/performance characteristics for modern Android.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is Android SDK and what does it include?",
        "a": [
            "SDK is the official software kit for Android app development.",
            "It includes platform tools, build tools, emulator, APIs, and debugging utilities.",
            "Used along with Android Studio for coding, building, testing, and packaging apps.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is AVD and why is it important?",
        "a": [
            "AVD means Android Virtual Device.",
            "It simulates a real Android phone/tablet configuration on a computer.",
            "Used to test app behavior across API levels, screen sizes, and hardware profiles.",
        ],
        "type": "Theory",
    },
    {
        "q": "List key Android OS features usually asked in viva.",
        "a": [
            "Open source and customizable platform.",
            "Strong support for connectivity, media, storage, notifications, and multitasking.",
            "Large application ecosystem and device compatibility.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is the role of AndroidManifest.xml?",
        "a": [
            "Declares app package, components (activities/services/receivers/providers), and permissions.",
            "Defines app metadata like launcher activity, intent filters, and themes.",
            "Without proper manifest entries, components cannot be recognized by the OS.",
        ],
        "type": "Theory",
    },
    {
        "q": "Explain Android architecture layers.",
        "a": [
            "Linux Kernel layer (drivers, memory, process management).",
            "Native libraries and Android Runtime layer.",
            "Application framework layer (system services, managers, APIs).",
            "Applications layer (user and system apps).",
        ],
        "type": "Theory",
    },
    {
        "q": "Context in Android: what and why?",
        "a": [
            "Context gives access to app environment and system services.",
            "Used for resources, launching activities, inflating layouts, and file access.",
            "Common forms: Application context and Activity context.",
        ],
        "type": "Theory",
    },
    {
        "q": "Activity lifecycle: which callbacks are most important for viva?",
        "a": [
            "Core callbacks: onCreate, onStart, onResume, onPause, onStop, onDestroy.",
            "onCreate initializes UI/state; onPause saves transient state.",
            "Lifecycle awareness prevents crashes, leaks, and state loss.",
        ],
        "type": "Theory",
    },
    {
        "q": "Explicit vs Implicit Intent.",
        "a": [
            "Explicit Intent targets a specific component/class.",
            "Implicit Intent describes an action and lets Android choose a suitable app/component.",
            "Common viva example: explicit for internal navigation, implicit for opening URL/SMS/share.",
        ],
        "type": "Theory",
    },
    {
        "q": "How is data passed between activities?",
        "a": [
            "Use Intent extras (putExtra/getStringExtra etc.).",
            "For complex objects, use Serializable/Parcelable.",
            "Validate nulls/defaults while reading extras in target activity.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is a Service? Types often asked?",
        "a": [
            "A Service runs long operations without direct UI.",
            "Types: foreground service, background service, bound service.",
            "Foreground services require notification and are less likely to be killed.",
        ],
        "type": "Theory",
    },
    {
        "q": "Broadcast Receiver: use case and flow.",
        "a": [
            "Receives and reacts to system/app broadcast events.",
            "Can be registered in manifest or dynamically in code.",
            "Typical events: connectivity change, boot complete, custom actions.",
        ],
        "type": "Theory",
    },
    {
        "q": "What are Android resources?",
        "a": [
            "Externalized non-code assets: strings, colors, dimensions, drawables, layouts, styles.",
            "Managed under res/ folders for maintainability and localization.",
            "Accessed via generated R class IDs.",
        ],
        "type": "Theory",
    },
    {
        "q": "Why use strings.xml instead of hardcoded strings?",
        "a": [
            "Improves maintainability and consistency.",
            "Enables localization and multi-language support.",
            "Avoids duplication and supports better UI updates.",
        ],
        "type": "Theory",
    },
    {
        "q": "Style vs Theme in Android.",
        "a": [
            "Style applies formatting to a specific View or view group.",
            "Theme is a global style applied at app/activity scope.",
            "Themes enable consistent branding and Material design behavior.",
        ],
        "type": "Theory",
    },
    {
        "q": "How to support localization in Android?",
        "a": [
            "Create locale-specific resources like values-en, values-hi, etc.",
            "Keep user-facing text in resource files, not code.",
            "Android picks best matching resource based on device locale.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is Material Design and why does it matter?",
        "a": [
            "A design system for consistent, responsive, accessible Android UI.",
            "Focuses on hierarchy, motion, color, typography, and component behavior.",
            "Helps create modern interfaces with predictable user experience.",
        ],
        "type": "Theory",
    },
    {
        "q": "LinearLayout basics and common attributes.",
        "a": [
            "Arranges children in vertical or horizontal direction.",
            "Key attributes: orientation, layout_weight, gravity, weightSum.",
            "Useful for simple stacked or row-based forms/screens.",
        ],
        "type": "Theory",
    },
    {
        "q": "Why was AbsoluteLayout deprecated?",
        "a": [
            "It uses fixed coordinates, so UI breaks on different screens/resolutions.",
            "Not responsive or maintainable across devices.",
            "ConstraintLayout/RelativeLayout are preferred for adaptive design.",
        ],
        "type": "Theory",
    },
    {
        "q": "ConstraintLayout advantages over older layouts.",
        "a": [
            "Supports flexible, responsive positioning via constraints.",
            "Reduces deeply nested layouts, improving performance/readability.",
            "Suitable for complex modern UI screens.",
        ],
        "type": "Theory",
    },
    {
        "q": "FrameLayout and RelativeLayout: when to use?",
        "a": [
            "FrameLayout is for overlapping or single-child container patterns.",
            "RelativeLayout positions views relative to parent/sibling rules.",
            "Pick layout based on screen complexity and maintainability.",
        ],
        "type": "Theory",
    },
    {
        "q": "TextView, EditText, Button: what are viva-level differences?",
        "a": [
            "TextView displays read-only text.",
            "EditText takes user input and supports input types/validation.",
            "Button triggers actions, usually via click listeners.",
        ],
        "type": "Theory",
    },
    {
        "q": "Button vs ImageButton.",
        "a": [
            "Button primarily shows text label and action.",
            "ImageButton uses image drawable as action control.",
            "Both support click listeners; accessibility labels are critical for ImageButton.",
        ],
        "type": "Theory",
    },
    {
        "q": "CheckBox vs RadioButton.",
        "a": [
            "CheckBox allows multiple independent selections.",
            "RadioButton allows single selection in a RadioGroup.",
            "Use according to single-choice vs multi-choice requirement.",
        ],
        "type": "Theory",
    },
    {
        "q": "Option Menu vs Context Menu.",
        "a": [
            "Options menu gives app/global actions (toolbar/menu).",
            "Context menu gives actions related to selected item/view.",
            "Context menus are usually triggered via long press.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is RecyclerView and why is it better than ListView?",
        "a": [
            "RecyclerView efficiently renders large lists using view recycling.",
            "Uses ViewHolder pattern and customizable LayoutManager.",
            "Supports animations and multiple item layouts more cleanly than ListView.",
        ],
        "type": "Theory",
    },
    {
        "q": "What are RecyclerView LayoutManagers?",
        "a": [
            "LinearLayoutManager for vertical/horizontal list.",
            "GridLayoutManager for grid presentation.",
            "StaggeredGridLayoutManager for variable-size grid/masonry style.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is Fragment and why use it?",
        "a": [
            "Fragment is a reusable UI/controller part inside an Activity.",
            "Enables modular, dynamic, and multi-pane interfaces.",
            "Improves reusability and supports better screen adaptation.",
        ],
        "type": "Theory",
    },
    {
        "q": "Explain Fragment lifecycle quickly.",
        "a": [
            "Key sequence: onAttach, onCreate, onCreateView, onStart, onResume, onPause, onStop, onDestroyView, onDestroy, onDetach.",
            "UI is inflated in onCreateView.",
            "Proper lifecycle handling avoids leaks and state issues.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is FragmentManager and back stack?",
        "a": [
            "FragmentManager performs add/replace/remove fragment transactions.",
            "Back stack stores transaction history for back navigation.",
            "Use addToBackStack when you want previous fragment state on back press.",
        ],
        "type": "Theory",
    },
    {
        "q": "What is WebView and one key security caution?",
        "a": [
            "WebView displays web content inside an app.",
            "JavaScript can be enabled when required for functionality.",
            "Never load untrusted content with risky settings; validate URLs and permissions.",
        ],
        "type": "Theory",
    },
    {
        "q": "ScrollView limitation commonly asked in viva.",
        "a": [
            "ScrollView supports vertical scrolling for only one direct child.",
            "Use a container (e.g., LinearLayout) as the child for multiple controls.",
            "For large data lists, prefer RecyclerView over ScrollView.",
        ],
        "type": "Theory",
    },
    {
        "q": "Practical-1: Compare Android with Windows, Linux, and iOS in one answer.",
        "a": [
            "Android and Linux share open-source kernel roots; iOS/Windows are more controlled ecosystems.",
            "Android app ecosystem uses Play Store and Java/Kotlin stack; iOS uses Swift/Obj-C.",
            "Key comparison axes: licensing, kernel, UI model, tools, security update model.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-2: Steps to set up JDK, Android Studio, and SDK.",
        "a": [
            "Install JDK and set environment if required.",
            "Install Android Studio and complete setup wizard.",
            "Install required SDK platforms/build tools from SDK Manager and verify emulator run.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-3: Why configure AVD before coding?",
        "a": [
            "AVD gives immediate testing without physical device dependency.",
            "You can test different API levels and screen profiles.",
            "It helps catch UI/layout/compatibility bugs early.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-4: Hello World app flow (files involved).",
        "a": [
            "main activity class sets up the screen (onCreate + setContentView).",
            "Layout XML defines UI widgets to display text.",
            "Manifest declares launcher activity and app metadata.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-5: Linear layout implementation viva points.",
        "a": [
            "Set orientation vertical/horizontal according to design.",
            "Use layout_weight for proportional sizing.",
            "Choose margins/padding carefully for readable spacing.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-6: Frame/Table/Relative layout - when to pick which?",
        "a": [
            "FrameLayout for overlays/simple stacking.",
            "TableLayout for row-column style form arrangement.",
            "RelativeLayout for rule-based placement relative to siblings/parent.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-7: Name input + greeting app - key implementation logic.",
        "a": [
            "Take input from EditText.",
            "On button click, read text and build greeting message.",
            "Display output in TextView/Toast with empty-input handling.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-8: User form screen - likely viva follow-up question.",
        "a": [
            "Use suitable input widgets: EditText, RadioGroup, Spinner, DatePicker.",
            "Validate fields before submit (required, format, numeric age).",
            "Render collected data below submit button in structured output.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-9: Passing data from one Activity to another using Intent.",
        "a": [
            "Create explicit Intent from Activity A to B.",
            "Attach values using putExtra.",
            "Read extras in target activity and bind to UI.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-10: Send SMS with Intent - viva-safe explanation.",
        "a": [
            "Use implicit intent with SMS URI/action to open messaging app.",
            "Prefill number/body with extras/URI parameters.",
            "Handle missing SMS app or invalid number gracefully.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-11: Fragment-based app - common examiner question.",
        "a": [
            "Create fragment classes and their XML layouts.",
            "Host fragments in activity container.",
            "Use FragmentManager transaction to switch/add fragments dynamically.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-12: Radio button app - what to explain if asked 'how it works'?",
        "a": [
            "RadioButtons are grouped in RadioGroup for single selection.",
            "Fetch selected radio ID on button click.",
            "Map selected option to output text/action.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-13: Menu app - likely viva checks.",
        "a": [
            "Define menu XML under res/menu.",
            "Inflate in onCreateOptionsMenu.",
            "Handle selections in onOptionsItemSelected and trigger required action.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "Practical-14: Registration app with database - architecture answer.",
        "a": [
            "Collect validated form fields from UI.",
            "Persist data in SQLite table via helper/repository pattern.",
            "Provide confirmation and optionally fetch/display stored records.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "What validation points should be added in registration/login forms?",
        "a": [
            "Check required fields and proper formats (email/phone/password length).",
            "Prevent SQL injection style mistakes using parameterized queries.",
            "Show clear error messages and never crash on invalid input.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "What is the role of onCreate() in practical programs?",
        "a": [
            "Entry point for activity initialization.",
            "Bind layout with setContentView and initialize view references/listeners.",
            "Restore state and prepare initial UI data.",
        ],
        "type": "Practical Viva",
    },
    {
        "q": "If app crashes during viva demo, what debugging checklist should you say?",
        "a": [
            "Check Logcat stack trace and identify failing line/component.",
            "Verify manifest declarations, IDs in XML, null checks, and permissions.",
            "Reproduce step-by-step and test on emulator/device with same API level.",
        ],
        "type": "Practical Viva",
    },
]

if len(items) < 50:
    raise ValueError(f"Expected at least 50 questions, got {len(items)}")
items = items[:50]

md_path = "/Users/trylub/Desktop/priceiq-main/MAD_Top_50_Viva_Questions.md"
pdf_path = "/Users/trylub/Desktop/priceiq-main/MAD_Top_50_Viva_Questions.pdf"

with open(md_path, "w", encoding="utf-8") as f:
    f.write("# Mobile App Development (MAD) - Top 50 Likely Viva Questions\n\n")
    f.write("Prepared from: Question Bank - 2 (Unit I-IV) + MAD Lab Manual\n\n")
    f.write(f"Prepared on: {date.today().isoformat()}\n\n")
    f.write("## How to Use\n")
    f.write("- First revise Q1-Q34 for theory viva.\n")
    f.write("- Then revise Q35-Q50 for practical viva.\n")
    f.write("- Learn key points, not long paragraphs.\n\n")
    for i, it in enumerate(items, 1):
        f.write(f"## Q{i}. [{it['type']}] {it['q']}\n")
        for p in it["a"]:
            f.write(f"- {p}\n")
        f.write("\n")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=colors.black))
styles.add(ParagraphStyle(name="Meta", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=12, textColor=colors.black))
styles.add(ParagraphStyle(name="Q", parent=styles["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14, spaceBefore=8, spaceAfter=4, textColor=colors.black))
styles.add(ParagraphStyle(name="A", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=13, leftIndent=12, bulletIndent=2, spaceAfter=2, textColor=colors.black))
styles.add(ParagraphStyle(name="Type", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=9, leading=11, textColor=colors.HexColor("#333333"), spaceAfter=2))


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawString(2 * cm, 1.2 * cm, "MAD Top 50 Viva Questions")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=1.8 * cm,
    leftMargin=1.8 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.8 * cm,
)

story = []
story.append(Paragraph("Mobile App Development (MAD)", styles["TitleCustom"]))
story.append(Paragraph("Top 50 Likely Viva Questions (Theory + Practical)", styles["Heading2"]))
story.append(Spacer(1, 6))
story.append(Paragraph("Prepared from: Question Bank - 2 (Unit I-IV) and MAD Lab Manual", styles["Meta"]))
story.append(Paragraph(f"Prepared on: {date.today().strftime('%d %b %Y')}", styles["Meta"]))
story.append(Spacer(1, 8))
story.append(Paragraph("Revision plan: Q1-Q34 Theory | Q35-Q50 Practical", styles["Meta"]))
story.append(Spacer(1, 10))

for i, it in enumerate(items, 1):
    story.append(Paragraph(f"Q{i}. {it['q']}", styles["Q"]))
    story.append(Paragraph(f"Type: {it['type']}", styles["Type"]))
    for p in it["a"]:
        story.append(Paragraph(p, styles["A"], bulletText="-"))
    story.append(Spacer(1, 4))


doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(f"Created: {pdf_path}")
print(f"Created: {md_path}")
