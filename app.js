"use strict";

/* ------------------------------------------------------------------ text */
const I18N = {
  en: {
    nav_home: "Home", nav_meters: "Meters", nav_calc: "Calculator", loading: "Loading...",
    login_title: "Log in", signup_title: "Create your account",
    name: "Name", email: "Email", password: "Password", password_hint: "At least 8 characters",
    login_btn: "Log in", signup_btn: "Create account",
    have_account: "Already have an account?", no_account: "New to WattWise?",
    logout: "Log out", account: "Account", close: "Close", cancel: "Cancel", save: "Save",
    delete_account: "Delete account",
    delete_hint: "This permanently deletes your meters and bills. Enter your password to continue.",
    delete_btn: "Delete my account",
    hello: "Hi, {name}! 🤖", welcome: "Welcome to WattWise. Here is your electricity at a glance.",
    due_label: "Amount due", no_due: "Nothing due", stat_unpaid: "Unpaid bills", stat_overdue: "Overdue",
    stat_next: "Next due date",
    home_empty: "You have no meters yet. Add your first meter to get started.", add_first: "Add a meter",
    open_meters: "Open meters", open_calc: "Calculate a bill",
    meters_title: "Meters", no_meters: "No meters yet. Use Add meter to start.",
    add_meter: "Add meter", paste_sms: "Paste SMS", add_bill: "Add bill", edit: "Edit", delete: "Delete",
    edit_meter: "Edit meter", delete_meter: "Delete meter", edit_bill: "Edit bill",
    meter_name: "Meter name (Home / Shop)", sc_no: "SC number",
    amount: "Amount (Rs.)", units_opt: "Units (optional)", due_date: "Due date",
    paid_on_opt: "Paid on", paid_on_hint: "Leave empty if not paid yet",
    sms_title: "Paste TANGEDCO SMS", sms_label: "SMS text", sms_btn: "Add from SMS",
    confirm_delete_meter: "Delete this meter and all its bills?", confirm_delete_bill: "Delete this bill?",
    paid_btn: "Mark paid", add_units: "Add units", enter_units: "Enter the units shown on the bill",
    last_bill: "Last bill: {u} units", daily: "Daily: about {d} units",
    next_cap: "Next bill, rough estimate", need_units: "Add units to a bill to see estimates",
    why: "Why did my bill change?", unpaid: "Unpaid bills", history: "Bill history",
    due: "Due", paid_on: "Paid", units_word: "units",
    st_overdue: "Overdue", st_due_soon: "Due soon", st_upcoming: "Upcoming", st_paid: "Paid",
    type_due: "Bill", type_paid: "Payment",
    sms_saved: "Saved", sms_already_exists: "Already added", sms_marked_paid: "Marked as paid",
    sms_no_matching_bill: "No matching bill", sms_add_meter_first: "Add the meter first",
    calc_title: "EB bill calculator", calc_units: "Units used in 2 months", calc_btn: "Calculate",
    calc_total: "Estimated bill", calc_free_line: "Units 1 to {to}", free_word: "Free",
    calc_line: "Units {from} to {to}: {units} × Rs.{rate}", calc_avg: "Average Rs.{a} per unit",
    calc_note_home: "Estimate for home (domestic) connections billed every 2 months. Shops, offices and industry use different rates.",
    calc_note_cliff: "Above 500 units the free allowance drops from 200 to 100 units.",
    calc_checked: "Rates checked on {date}.",
    limit_title: "Usage limit check", start_reading: "Reading on last bill", current_reading: "Meter reading now",
    days_passed: "Days since last bill", limit_units: "Your limit (units)", check_btn: "Check",
    limit_result: "Used {used}. At this pace about {projected} units in 60 days: {status}",
    lim_safe: "Within limit", lim_warning: "Close to limit", lim_exceeded: "Limit exceeded",
    err_bad_credentials: "Incorrect email or password",
    err_email_exists: "An account with this email already exists",
    err_too_many_attempts: "Too many attempts. Try again in a few minutes.",
    err_weak_password: "Use at least 8 characters, and avoid common passwords",
    err_bad_email: "Enter a valid email address", err_not_logged_in: "Please log in again",
    err_sc_exists: "This SC number is already added", err_sms_unreadable: "Could not read this SMS",
    err_bill_exists: "A bill for this date already exists", err_bad_values: "Please check the values",
    err_not_found: "Not found", err_generic: "Something went wrong. Please try again.",
    saved_ok: "Saved",
    watch_title: "Watch your units",
    watch_near: "{name}: about {e} units expected, close to the {t}-unit mark",
    watch_over: "{name}: about {e} units expected, above the {t}-unit mark",
    watch_note: "Above {t} units you get 100 free units instead of 200. One unit over {t} adds about Rs.{j}.",
    forgot_link: "Forgot password?", forgot_title: "Reset your password", forgot_btn: "Send reset link",
    forgot_sent: "If this email has an account, a reset link is on its way. It works for 30 minutes.",
    forgot_off: "Password reset by email is not set up yet. Please contact the person who runs this app.",
    back_login: "Back to log in", reset_title: "Choose a new password", new_password: "New password",
    reset_btn: "Save password", reset_done: "Password changed. Log in with your new password.",
    err_bad_reset_link: "This reset link is invalid or expired. Ask for a new one.",
    remind: "Remind me", remind_title: "Electricity bill due",
    app_title: "Appliance cost", app_watts: "Power in watts (see the label on the appliance)",
    app_hours: "Hours used per day", app_days: "Days in the bill (about 60)",
    app_base: "Units you use per bill without it", app_btn: "Find cost",
    app_result: "Adds about {u} units and Rs.{c} to one bill.",
    app_note: "Label watts is the maximum draw. Air conditioners and fridges switch on and off, so real use is usually lower.",
    trend_title: "Units per bill", export_csv: "Export bills (CSV)"
  },
  ta: {
    nav_home: "முகப்பு", nav_meters: "மீட்டர்கள்", nav_calc: "கணக்கீடு", loading: "ஏற்றுகிறது...",
    login_title: "உள்நுழைக", signup_title: "கணக்கை உருவாக்குக",
    name: "பெயர்", email: "மின்னஞ்சல்", password: "கடவுச்சொல்", password_hint: "குறைந்தது 8 எழுத்துகள்",
    login_btn: "உள்நுழை", signup_btn: "கணக்கை உருவாக்கு",
    have_account: "ஏற்கனவே கணக்கு உள்ளதா?", no_account: "WattWise-க்கு புதியவரா?",
    logout: "வெளியேறு", account: "கணக்கு", close: "மூடு", cancel: "ரத்து செய்", save: "சேமி",
    delete_account: "கணக்கை நீக்கு",
    delete_hint: "உங்கள் மீட்டர்கள் மற்றும் பில்கள் அனைத்தும் நிரந்தரமாக நீக்கப்படும். தொடர உங்கள் கடவுச்சொல்லை உள்ளிடவும்.",
    delete_btn: "என் கணக்கை நீக்கு",
    hello: "வணக்கம், {name}! 🤖", welcome: "WattWise-க்கு வரவேற்கிறோம். உங்கள் மின்சாரக் கணக்கு ஒரே பார்வையில்.",
    due_label: "செலுத்த வேண்டிய தொகை", no_due: "நிலுவை இல்லை", stat_unpaid: "செலுத்தாத பில்கள்",
    stat_overdue: "தாமதமானவை", stat_next: "அடுத்த கடைசி தேதி",
    home_empty: "இன்னும் மீட்டர் எதுவும் இல்லை. தொடங்க முதல் மீட்டரைச் சேர்க்கவும்.", add_first: "மீட்டர் சேர்",
    open_meters: "மீட்டர்களைத் திற", open_calc: "பில் கணக்கிடு",
    meters_title: "மீட்டர்கள்", no_meters: "இன்னும் மீட்டர் இல்லை. தொடங்க \"மீட்டர் சேர்\" என்பதை அழுத்தவும்.",
    add_meter: "மீட்டர் சேர்", paste_sms: "SMS ஒட்டு", add_bill: "பில் சேர்", edit: "திருத்து", delete: "நீக்கு",
    edit_meter: "மீட்டரைத் திருத்து", delete_meter: "மீட்டரை நீக்கு", edit_bill: "பில்லைத் திருத்து",
    meter_name: "மீட்டர் பெயர் (வீடு / கடை)", sc_no: "SC எண்",
    amount: "தொகை (ரூ.)", units_opt: "யூனிட்கள் (விருப்பம்)", due_date: "கடைசி தேதி",
    paid_on_opt: "செலுத்திய தேதி", paid_on_hint: "இன்னும் செலுத்தவில்லை எனில் காலியாக விடவும்",
    sms_title: "TANGEDCO SMS-ஐ ஒட்டவும்", sms_label: "SMS உரை", sms_btn: "SMS-இலிருந்து சேர்",
    confirm_delete_meter: "இந்த மீட்டரையும் அதன் பில்கள் அனைத்தையும் நீக்கவா?", confirm_delete_bill: "இந்த பில்லை நீக்கவா?",
    paid_btn: "செலுத்தியதாகக் குறி", add_units: "யூனிட் சேர்", enter_units: "பில்லில் உள்ள யூனிட்களை உள்ளிடவும்",
    last_bill: "கடைசி பில்: {u} யூனிட்", daily: "தினசரி: சுமார் {d} யூனிட்",
    next_cap: "அடுத்த பில் (தோராயம்)", need_units: "கணிப்பைப் பார்க்க பில்லில் யூனிட்களைச் சேர்க்கவும்",
    why: "பில் ஏன் மாறியது?", unpaid: "செலுத்தாத பில்கள்", history: "பில் வரலாறு",
    due: "கடைசி தேதி", paid_on: "செலுத்தியது", units_word: "யூனிட்",
    st_overdue: "தாமதம்", st_due_soon: "விரைவில்", st_upcoming: "வரவிருக்கிறது", st_paid: "செலுத்தப்பட்டது",
    type_due: "பில்", type_paid: "கட்டணம்",
    sms_saved: "சேமிக்கப்பட்டது", sms_already_exists: "ஏற்கனவே உள்ளது", sms_marked_paid: "செலுத்தியதாகக் குறிக்கப்பட்டது",
    sms_no_matching_bill: "பொருந்தும் பில் இல்லை", sms_add_meter_first: "முதலில் மீட்டரைச் சேர்க்கவும்",
    calc_title: "மின் கட்டணக் கணக்கீடு", calc_units: "2 மாதங்களில் பயன்படுத்திய யூனிட்", calc_btn: "கணக்கிடு",
    calc_total: "மதிப்பீட்டுக் கட்டணம்", calc_free_line: "யூனிட் 1 முதல் {to} வரை", free_word: "இலவசம்",
    calc_line: "யூனிட் {from} முதல் {to} வரை: {units} × ரூ.{rate}", calc_avg: "ஒரு யூனிட்டுக்கு சராசரி ரூ.{a}",
    calc_note_home: "2 மாதங்களுக்கு ஒருமுறை பில் வரும் வீட்டு மின் இணைப்புக்கான மதிப்பீடு. கடைகள், அலுவலகங்கள், தொழிற்சாலைகளுக்கு வேறு கட்டணம்.",
    calc_note_cliff: "500 யூனிட்டைத் தாண்டினால் இலவச யூனிட் 200-இலிருந்து 100 ஆகக் குறையும்.",
    calc_checked: "கட்டண விகிதங்கள் {date} அன்று சரிபார்க்கப்பட்டன.",
    limit_title: "பயன்பாட்டு வரம்புச் சோதனை", start_reading: "முந்தைய பில்லின் ரீடிங்", current_reading: "இப்போதைய மீட்டர் ரீடிங்",
    days_passed: "முந்தைய பில்லிலிருந்து கடந்த நாட்கள்", limit_units: "உங்கள் வரம்பு (யூனிட்)", check_btn: "சோதி",
    limit_result: "பயன்படுத்தியது {used}. இதே வேகத்தில் 60 நாட்களில் சுமார் {projected} யூனிட்: {status}",
    lim_safe: "வரம்புக்குள்", lim_warning: "வரம்பை நெருங்குகிறது", lim_exceeded: "வரம்பைத் தாண்டிவிட்டது",
    err_bad_credentials: "மின்னஞ்சல் அல்லது கடவுச்சொல் தவறு",
    err_email_exists: "இந்த மின்னஞ்சலில் ஏற்கனவே கணக்கு உள்ளது",
    err_too_many_attempts: "பல முறை முயற்சித்துவிட்டீர்கள். சில நிமிடங்கள் கழித்து முயலவும்.",
    err_weak_password: "குறைந்தது 8 எழுத்துகள் தேவை; எளிதில் ஊகிக்கக்கூடிய கடவுச்சொல் வேண்டாம்",
    err_bad_email: "சரியான மின்னஞ்சலை உள்ளிடவும்", err_not_logged_in: "மீண்டும் உள்நுழையவும்",
    err_sc_exists: "இந்த SC எண் ஏற்கனவே சேர்க்கப்பட்டுள்ளது", err_sms_unreadable: "இந்த SMS-ஐப் படிக்க முடியவில்லை",
    err_bill_exists: "இந்த தேதிக்கு பில் ஏற்கனவே உள்ளது", err_bad_values: "மதிப்புகளைச் சரிபார்க்கவும்",
    err_not_found: "கிடைக்கவில்லை", err_generic: "ஏதோ தவறு நடந்தது. மீண்டும் முயலவும்.",
    saved_ok: "சேமிக்கப்பட்டது",
    watch_title: "யூனிட்டைக் கவனியுங்கள்",
    watch_near: "{name}: சுமார் {e} யூனிட் எதிர்பார்க்கப்படுகிறது, {t}-யூனிட் வரம்புக்கு அருகில்",
    watch_over: "{name}: சுமார் {e} யூனிட் எதிர்பார்க்கப்படுகிறது, {t}-யூனிட் வரம்பைத் தாண்டும்",
    watch_note: "{t} யூனிட்டுக்கு மேல் சென்றால் 200-க்குப் பதில் 100 இலவச யூனிட் மட்டுமே கிடைக்கும். {t}-ஐத் தாண்டும் ஒரு யூனிட் சுமார் Rs.{j} கூடுதலாகும்.",
    forgot_link: "கடவுச்சொல்லை மறந்துவிட்டீர்களா?", forgot_title: "கடவுச்சொல்லை மீட்டமை", forgot_btn: "மீட்டமைப்பு இணைப்பை அனுப்பு",
    forgot_sent: "இந்த மின்னஞ்சலுக்குக் கணக்கு இருந்தால், மீட்டமைப்பு இணைப்பு அனுப்பப்படும். அது 30 நிமிடங்கள் செல்லும்.",
    forgot_off: "மின்னஞ்சல் மூலம் கடவுச்சொல் மீட்டமைப்பு இன்னும் அமைக்கப்படவில்லை. இந்த ஆப்பை நடத்துபவரைத் தொடர்பு கொள்ளவும்.",
    back_login: "உள்நுழைவுக்குத் திரும்பு", reset_title: "புதிய கடவுச்சொல்லைத் தேர்ந்தெடுக்கவும்", new_password: "புதிய கடவுச்சொல்",
    reset_btn: "கடவுச்சொல்லைச் சேமி", reset_done: "கடவுச்சொல் மாற்றப்பட்டது. புதிய கடவுச்சொல்லுடன் உள்நுழையவும்.",
    err_bad_reset_link: "இந்த மீட்டமைப்பு இணைப்பு தவறானது அல்லது காலாவதியானது. புதிய இணைப்பைக் கேளுங்கள்.",
    remind: "நினைவூட்டு", remind_title: "மின் கட்டணம் செலுத்த வேண்டிய நாள்",
    app_title: "சாதனத்தின் மின் செலவு", app_watts: "வாட்ஸ் (சாதனத்தில் உள்ள லேபிளைப் பார்க்கவும்)",
    app_hours: "ஒரு நாளில் பயன்படுத்தும் மணி நேரம்", app_days: "பில் காலத்தின் நாட்கள் (சுமார் 60)",
    app_base: "இது இல்லாமல் ஒரு பில்லில் பயன்படுத்தும் யூனிட்", app_btn: "செலவைக் காண்",
    app_result: "ஒரு பில்லில் சுமார் {u} யூனிட்டும் Rs.{c} செலவும் கூடும்.",
    app_note: "லேபிளில் உள்ள வாட்ஸ் அதிகபட்ச அளவு. ஏசி, குளிர்சாதனப் பெட்டி போன்றவை இடையிடையே நின்று இயங்குவதால் உண்மையான பயன்பாடு பொதுவாகக் குறைவாக இருக்கும்.",
    trend_title: "பில்லுக்கான யூனிட்கள்", export_csv: "பில்களைப் பதிவிறக்கு (CSV)"
  }
};

/* --------------------------------------------------------------- helpers */
const state = { lang: "en", user: null, rolled: false, seq: 0 };
const $ = id => document.getElementById(id);

function store(op, k, v) {
  try { return op === "get" ? localStorage.getItem(k) : localStorage.setItem(k, v); } catch { return null; }
}
function t(k, vars) {
  let s = (I18N[state.lang] && I18N[state.lang][k]) ?? I18N.en[k] ?? k;
  for (const [a, b] of Object.entries(vars || {})) s = s.replaceAll("{" + a + "}", b);
  return s;
}
function el(tag, props, ...kids) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (k === "class") n.className = v;
    else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else n.setAttribute(k, v);
  }
  for (const c of kids.flat(Infinity)) {
    if (c == null) continue;
    n.append(typeof c === "object" ? c : document.createTextNode(String(c)));
  }
  return n;
}
function svgIcon(d) {
  const ns = "http://www.w3.org/2000/svg";
  const s = document.createElementNS(ns, "svg");
  s.setAttribute("viewBox", "0 0 24 24");
  s.setAttribute("aria-hidden", "true");
  const p = document.createElementNS(ns, "path");
  p.setAttribute("d", d);
  s.append(p);
  return s;
}
const rs = n => "Rs." + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 2 });
const fmtDate = s => new Date(s + "T00:00:00").toLocaleDateString(
  state.lang === "ta" ? "ta-IN" : "en-IN", { day: "numeric", month: "short", year: "numeric" });
function show(...kids) { $("view").replaceChildren(...kids.flat()); }
function errText(e) {
  const key = "err_" + (e && e.code);
  return I18N.en[key] ? t(key) : t("err_generic");
}

async function api(path, opts = {}) {
  const { silent, ...init } = opts;
  const res = await fetch("/api" + path, {
    ...init, headers: { "Content-Type": "application/json", ...(init.headers || {}) }
  });
  let data = null;
  try { data = await res.json(); } catch { /* empty body */ }
  if (!res.ok) {
    const e = new Error("api");
    e.status = res.status;
    e.code = typeof (data && data.detail) === "string" ? data.detail : "bad_values";
    if (res.status === 401 && e.code === "not_logged_in" && !silent) { state.user = null; go("#/login"); }
    throw e;
  }
  return data;
}
const send = (method, path, body) => api(path, { method, body: body === undefined ? undefined : JSON.stringify(body) });

/* ----------------------------------------------------------------- routes */
const AUTH = ["#/login", "#/signup", "#/forgot", "#/reset"];
function go(h) { if (location.hash === h) route(); else location.hash = h; }
function refresh() { route(); }

function route() {
  const full = location.hash || "#/";
  const h = full.split("?")[0];
  if (h === "#/reset" && state.user) { try { send("POST", "/auth/logout"); } catch { /* ignore */ } state.user = null; }
  if (!state.user && !AUTH.includes(h)) return go("#/login");
  if (state.user && AUTH.includes(h)) return go("#/");
  chrome(h);
  const views = {
    "#/": home, "#/meters": meters, "#/calculator": calculator,
    "#/login": () => auth("login"), "#/signup": () => auth("signup"),
    "#/forgot": forgotPage, "#/reset": () => resetPage(new URLSearchParams(full.split("?")[1] || "").get("token") || "")
  };
  (views[h] || home)();
}
window.addEventListener("hashchange", () => { $("view").replaceChildren(); window.scrollTo(0, 0); route(); });

function chrome(h) {
  const on = !!state.user;
  document.body.classList.toggle("with-tabs", on);
  $("tabs").hidden = !on;
  $("acctBtn").hidden = !on;
  if (!on) return;
  $("acctBtn").textContent = (state.user.name.trim().charAt(0) || "?").toUpperCase();
  $("acctBtn").setAttribute("aria-label", t("account"));
  const tabs = [
    ["#/", "nav_home", "M3 11l9-8 9 8M5 10v10h14V10"],
    ["#/meters", "nav_meters", "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 12l4-4"],
    ["#/calculator", "nav_calc", "M6 3h12v18H6zM9 7h6M9 12h.01M12 12h.01M15 12h.01M9 16h.01M12 16h.01M15 16h.01"]
  ];
  $("tabs").replaceChildren(...tabs.map(([href, key, d]) =>
    el("a", { href, ...(href === h ? { "aria-current": "page" } : {}) }, svgIcon(d), t(key))));
}

/* ----------------------------------------------------------------- dialogs */
function openForm({ title, fields, submit, onSubmit, doneText }) {
  const dlg = $("modal");
  const msg = el("p", { class: "msg bad", role: "alert" });
  const inputs = {};
  const form = el("form", {});
  for (const f of fields) {
    const input = f.type === "textarea" ? el("textarea", { rows: "5" }) : el("input", { type: f.type || "text" });
    for (const [k, v] of Object.entries(f.attrs || {})) input.setAttribute(k, v);
    if (f.required) input.required = true;
    if (f.value != null) input.value = f.value;
    inputs[f.name] = input;
    form.append(el("label", {}, f.label, input, f.hint ? el("span", { class: "hint" }, f.hint) : null));
  }
  const btn = el("button", { class: "primary", type: "submit" }, submit);
  const actions = el("div", { class: "row" }, btn,
    el("button", { type: "button", onclick: () => dlg.close() }, t("cancel")));
  form.append(msg, actions);
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    msg.textContent = "";
    btn.disabled = true;
    try {
      const values = Object.fromEntries(Object.entries(inputs).map(([k, i]) => [k, i.value.trim()]));
      const result = await onSubmit(values);
      refresh();
      if (typeof result === "string") {          // show a result, keep the dialog open
        msg.className = "msg";
        msg.textContent = result;
        actions.replaceChildren(el("button", { class: "primary", type: "button", onclick: () => dlg.close() }, t("close")));
      } else dlg.close();
    } catch (e) {
      msg.className = "msg bad";
      msg.textContent = errText(e);
      btn.disabled = false;
    }
  });
  dlg.replaceChildren(el("h2", {}, title), form);
  dlg.showModal();
}

function openAccount() {
  const dlg = $("modal");
  const pw = el("input", { type: "password", autocomplete: "current-password" });
  const msg = el("p", { class: "msg bad", role: "alert" });
  dlg.replaceChildren(
    el("h2", {}, t("account")),
    el("p", { class: "muted" }, state.user.name, el("br"), state.user.email),
    el("div", { class: "row" },
      el("button", { class: "primary", onclick: logout }, t("logout")),
      el("button", { onclick: () => dlg.close() }, t("close"))),
    el("h3", {}, t("delete_account")),
    el("p", { class: "muted" }, t("delete_hint")),
    el("label", {}, t("password"), pw),
    el("button", { class: "danger solid", onclick: async () => {
      msg.textContent = "";
      try { await send("POST", "/me/delete", { password: pw.value }); dlg.close(); state.user = null; go("#/signup"); }
      catch (e) { msg.textContent = errText(e); }
    } }, t("delete_btn")),
    msg);
  dlg.showModal();
}
async function logout() {
  try { await send("POST", "/auth/logout"); } catch { /* already logged out */ }
  $("modal").close();
  state.user = null;
  go("#/login");
}

/* ------------------------------------------------------------------- auth */
function auth(mode) {
  const signup = mode === "signup";
  const msg = el("p", { class: "msg bad", role: "alert" });
  const mk = (type, auto, extra) => el("input", { type, autocomplete: auto, required: "", ...extra });
  const name = mk("text", "name", { maxlength: "40" });
  const email = mk("email", "email", { maxlength: "254" });
  const pw = mk("password", signup ? "new-password" : "current-password", { maxlength: "128", ...(signup ? { minlength: "8" } : {}) });
  const btn = el("button", { class: "primary", type: "submit" }, t(signup ? "signup_btn" : "login_btn"));
  const form = el("form", {},
    signup ? el("label", {}, t("name"), name) : null,
    el("label", {}, t("email"), email),
    el("label", {}, t("password"), pw, signup ? el("span", { class: "hint" }, t("password_hint")) : null),
    el("div", { class: "row" }, btn), msg);
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    msg.textContent = "";
    btn.disabled = true;
    try {
      const body = { email: email.value, password: pw.value, ...(signup ? { name: name.value } : {}) };
      state.user = await send("POST", signup ? "/auth/signup" : "/auth/login", body);
      go("#/");
    } catch (e) { msg.textContent = errText(e); btn.disabled = false; }
  });
  show(el("section", { class: "auth" },
    el("h1", {}, t(signup ? "signup_title" : "login_title")), form,
    signup ? null : el("p", { class: "switch" }, el("a", { href: "#/forgot" }, t("forgot_link"))),
    el("p", { class: "switch" }, t(signup ? "have_account" : "no_account"), " ",
      el("a", { href: signup ? "#/login" : "#/signup" }, t(signup ? "login_btn" : "signup_btn")))));
}

async function forgotPage() {
  let on = false;
  try { on = (await api("/auth/features", { silent: true })).reset_email; } catch { /* treat as off */ }
  const msg = el("p", { class: "msg", role: "status" });
  const email = el("input", { type: "email", autocomplete: "email", required: "", maxlength: "254" });
  const btn = el("button", { class: "primary", type: "submit" }, t("forgot_btn"));
  const form = el("form", {}, el("label", {}, t("email"), email), el("div", { class: "row" }, btn), msg);
  form.addEventListener("submit", async ev => {
    ev.preventDefault(); btn.disabled = true; msg.className = "msg";
    try { await send("POST", "/auth/forgot", { email: email.value }); msg.textContent = t("forgot_sent"); }
    catch (e) { msg.className = "msg bad"; msg.textContent = errText(e); btn.disabled = false; }
  });
  show(el("section", { class: "auth" }, el("h1", {}, t("forgot_title")),
    on ? form : el("p", { class: "note" }, t("forgot_off")),
    el("p", { class: "switch" }, el("a", { href: "#/login" }, t("back_login")))));
}

function resetPage(token) {
  const msg = el("p", { class: "msg bad", role: "alert" });
  const pw = el("input", { type: "password", autocomplete: "new-password", required: "", minlength: "8", maxlength: "128" });
  const btn = el("button", { class: "primary", type: "submit" }, t("reset_btn"));
  const form = el("form", {}, el("label", {}, t("new_password"), pw, el("span", { class: "hint" }, t("password_hint"))),
    el("div", { class: "row" }, btn), msg);
  form.addEventListener("submit", async ev => {
    ev.preventDefault(); btn.disabled = true; msg.className = "msg bad"; msg.textContent = "";
    try {
      await send("POST", "/auth/reset", { token, password: pw.value });
      form.replaceChildren(el("p", { class: "msg" }, t("reset_done")),
        el("div", { class: "row" }, el("button", { class: "primary", type: "button", onclick: () => go("#/login") }, t("login_btn"))));
    } catch (e) { msg.textContent = errText(e); btn.disabled = false; }
  });
  show(el("section", { class: "auth" }, el("h1", {}, t("reset_title")), token ? form : el("p", { class: "msg bad" }, t("err_bad_reset_link"))));
}

/* ------------------------------------------------------------------- home */
async function loadDash(mine) {
  if (!$("view").children.length) show(el("p", { class: "muted" }, t("loading")));
  try {
    const d = await api("/dashboard");
    return mine === state.seq ? d : null;
  } catch (e) {
    if (mine === state.seq && e.code !== "not_logged_in") show(el("p", { class: "msg bad" }, errText(e)));
    return null;
  }
}

function watchCards(d) {
  const ws = d.meters.filter(m => m.watch);
  if (!ws.length) return [];
  const w0 = ws[0].watch;
  return [el("section", { class: "watch" + (ws.some(m => m.watch.level === "over") ? " over" : "") },
    el("h3", {}, t("watch_title")),
    ...ws.map(m => el("p", {}, t("watch_" + m.watch.level, { name: m.name, e: m.watch.estimate, t: m.watch.threshold }))),
    el("p", { class: "muted" }, t("watch_note", { t: w0.threshold, j: w0.jump })))];
}

function trendChart(m) {
  const pts = m.bills.filter(b => b.units).slice(0, 6).reverse();
  if (pts.length < 2) return null;
  const W = 320, H = 130, top = 20, base = 104, bw = 34;
  const max = Math.max(...pts.map(b => b.units), 500);
  const gap = (W - pts.length * bw) / (pts.length + 1);
  const mon = new Intl.DateTimeFormat(state.lang === "ta" ? "ta-IN" : "en-IN", { month: "short", timeZone: "UTC" });
  let g = "";
  const y500 = base - (500 / max) * (base - top);
  g += `<line x1="0" x2="${W}" y1="${y500}" y2="${y500}" stroke="#ff7a66" stroke-dasharray="4 4" stroke-width="1"/>`;
  g += `<text x="${W}" y="${y500 - 4}" text-anchor="end" font-size="10" fill="#ff7a66">500</text>`;
  pts.forEach((b, i) => {
    const h = Math.max(2, (b.units / max) * (base - top));
    const x = gap + i * (bw + gap);
    const last = i === pts.length - 1;
    const fill = b.units > 500 ? "#ff7a66" : last ? "#f2a900" : "#8fd3d6";
    g += `<rect x="${x}" y="${base - h}" width="${bw}" height="${h}" rx="4" fill="${fill}"/>`;
    g += `<text x="${x + bw / 2}" y="${base - h - 5}" text-anchor="middle" font-size="11" font-weight="700" fill="#f4efe0">${Number(b.units)}</text>`;
    const mo = mon.format(new Date(b.due_date + "T00:00:00Z"));
    g += `<text x="${x + bw / 2}" y="${H - 6}" text-anchor="middle" font-size="11" fill="#9fc3c4">${mo.replace(/[<>&]/g, "")}</text>`;
  });
  const box = el("div", { class: "trend" }, el("h3", {}, t("trend_title")));
  const wrap = document.createElement("div");
  wrap.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${t("trend_title")}">${g}</svg>`;
  box.append(wrap.firstChild);
  return box;
}

async function home() {
  const mine = ++state.seq;
  const d = await loadDash(mine);
  if (!d) return;
  const tot = d.totals;
  const stat = (value, label, warn) => el("div", { class: "stat" + (warn ? " warn" : "") },
    el("b", {}, value), el("span", {}, label));
  const kids = [
    el("h1", { class: "hello" }, t("hello", { name: state.user.name })),
    el("p", { class: "lede" }, t("welcome"))
  ];
  if (!tot.meter_count) {
    kids.push(el("div", { class: "empty" }, el("p", {}, t("home_empty")),
      el("div", { class: "row tight" },
        el("button", { class: "primary", onclick: () => go("#/meters") }, t("add_first")),
        el("button", { onclick: () => go("#/calculator") }, t("open_calc")))));
  } else {
    kids.push(
      el("section", { class: "due" }, el("p", { class: "cap" }, t("due_label")),
        el("p", { class: "amt" }, tot.unpaid_count ? rs(tot.unpaid_amount) : t("no_due"))),
      ...watchCards(d),
      el("div", { class: "stats" },
        stat(tot.unpaid_count, t("stat_unpaid")),
        stat(tot.overdue_count, t("stat_overdue"), tot.overdue_count > 0),
        stat(tot.next_due ? fmtDate(tot.next_due.date) : "-", t("stat_next"))),
      el("div", { class: "row" },
        el("button", { class: "primary", onclick: () => go("#/meters") }, t("open_meters")),
        el("button", { onclick: () => go("#/calculator") }, t("open_calc"))));
  }
  show(kids);
}

/* ----------------------------------------------------------------- meters */
function odometer(n) {
  const digits = String(n).padStart(4, "0").split("");
  const wrap = el("div", { class: "odo", role: "img", "aria-label": n + " " + t("units_word") });
  digits.forEach((d, i) => {
    const strip = el("div", { class: "strip" }, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(x => el("span", {}, x)));
    strip.dataset.d = d;
    if (state.rolled) strip.style.setProperty("--d", d);
    wrap.append(el("div", { class: "cell" + (i === digits.length - 1 ? " last" : ""), "aria-hidden": "true" }, strip));
  });
  return wrap;
}
function rollOdometers() {
  requestAnimationFrame(() => requestAnimationFrame(() =>
    document.querySelectorAll(".strip").forEach(s => s.style.setProperty("--d", s.dataset.d))));
}

const meterFields = m => [
  { name: "name", label: t("meter_name"), required: true, value: m ? m.name : "", attrs: { maxlength: "40" } },
  { name: "sc_no", label: t("sc_no"), required: true, value: m ? m.sc_no : "",
    attrs: { inputmode: "numeric", pattern: "[0-9]{5,20}", maxlength: "20" } }
];
const billFields = b => [
  { name: "amount", label: t("amount"), type: "number", required: true, value: b ? b.amount : "",
    attrs: { min: "1", step: "any", inputmode: "decimal" } },
  { name: "units", label: t("units_opt"), type: "number", value: b && b.units ? b.units : "",
    attrs: { min: "1", step: "1", inputmode: "numeric" } },
  { name: "due_date", label: t("due_date"), type: "date", required: true, value: b ? b.due_date : "" },
  ...(b ? [{ name: "paid_date", label: t("paid_on_opt"), type: "date", value: b.paid_date || "", hint: t("paid_on_hint") }] : [])
];
const billBody = v => ({
  amount: Number(v.amount), units: v.units ? Number(v.units) : null, due_date: v.due_date,
  ...("paid_date" in v ? { paid_date: v.paid_date || null } : {})
});

function addMeter() {
  openForm({ title: t("add_meter"), fields: meterFields(), submit: t("add_meter"),
    onSubmit: v => send("POST", "/meters", v) });
}
function pasteSms() {
  openForm({ title: t("sms_title"), submit: t("sms_btn"),
    fields: [{ name: "text", label: t("sms_label"), type: "textarea", required: true, attrs: { maxlength: "60000" } }],
    onSubmit: async v => {
      const rows = await send("POST", "/sms", { text: v.text });
      return rows.map(r => t("type_" + r.type) + " " + rs(r.amount) +
        (r.units ? ", " + r.units + " " + t("units_word") : "") + ", " + r.date + ": " + t("sms_" + r.status)).join("\n");
    } });
}
function addBill(m) {
  openForm({ title: t("add_bill") + ": " + m.name, fields: billFields(null), submit: t("add_bill"),
    onSubmit: v => send("POST", "/bills", { meter_id: m.id, ...billBody(v) }) });
}
function editBill(b) {
  openForm({ title: t("edit_bill"), fields: billFields(b), submit: t("save"),
    onSubmit: v => send("PUT", "/bills/" + b.id, billBody(v)) });
}
function editMeter(m) {
  openForm({ title: t("edit_meter"), fields: meterFields(m), submit: t("save"),
    onSubmit: v => send("PUT", "/meters/" + m.id, v) });
}
async function action(fn) { try { await fn(); refresh(); } catch (e) { alert(errText(e)); } }

function remindFile(b, meterName) {
  const d = b.due_date.replaceAll("-", "");
  const next = new Date(b.due_date + "T00:00:00Z"); next.setUTCDate(next.getUTCDate() + 1);
  const end = next.toISOString().slice(0, 10).replaceAll("-", "");
  const esc = x => String(x).replace(/[\\;,]/g, m => "\\" + m).replace(/\r?\n/g, " ");
  const text = [
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//WattWise//EN", "BEGIN:VEVENT",
    "UID:bill-" + b.id + "@wattwise", "DTSTAMP:" + new Date().toISOString().replace(/[-:]|\.\d+/g, ""),
    "DTSTART;VALUE=DATE:" + d, "DTEND;VALUE=DATE:" + end,
    "SUMMARY:" + esc(t("remind_title") + ": " + meterName + " " + rs(b.amount)),
    "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(t("remind_title")), "TRIGGER:-P1D", "END:VALARM",
    "END:VEVENT", "END:VCALENDAR"].join("\r\n");
  const url = URL.createObjectURL(new Blob([text], { type: "text/calendar" }));
  const a = el("a", { href: url, download: "wattwise-bill-" + b.due_date + ".ics" });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);
}

function billRow(b, meterName) {
  const row = el("div", { class: "bill" },
    el("div", { class: "btop" }, el("b", {}, rs(b.amount)), el("span", { class: "chip " + b.status }, t("st_" + b.status))),
    el("div", { class: "binfo" },
      el("span", {}, t("due") + ": " + fmtDate(b.due_date)),
      b.units ? el("span", {}, b.units + " " + t("units_word")) : null,
      b.paid_date ? el("span", {}, t("paid_on") + ": " + fmtDate(b.paid_date)) : null));
  const actions = el("div", { class: "row tight" });
  if (!b.paid_date) {
    actions.append(el("button", { class: "primary sm",
      onclick: () => action(() => send("POST", "/bills/" + b.id + "/pay")) }, t("paid_btn")));
    actions.append(el("button", { class: "sm", onclick: () => remindFile(b, meterName) }, t("remind")));
    if (!b.units) actions.append(el("button", { class: "sm", onclick: () => {
      const v = parseInt(prompt(t("enter_units")), 10);
      if (v > 0) action(() => send("PUT", "/bills/" + b.id + "/units?units=" + v));
    } }, t("add_units")));
  }
  actions.append(
    el("button", { class: "sm", onclick: () => editBill(b) }, t("edit")),
    el("button", { class: "sm danger", onclick: () => {
      if (confirm(t("confirm_delete_bill"))) action(() => send("DELETE", "/bills/" + b.id));
    } }, t("delete")));
  row.append(actions);
  return row;
}

async function showExplain(id, box) {
  try {
    const d = await api("/meters/" + id + "/explain?lang=" + state.lang);
    box.replaceChildren(el("div", { class: "explain" }, ...(d.message ? [el("p", {}, d.message)] : [
      el("b", {}, d.headline),
      ...d.possible_reasons.map(r => el("p", {}, "• " + r)),
      ...d.tips.map(x => el("p", {}, "✔ " + x)),
      el("p", { class: "muted" }, d.note)])));
  } catch (e) { box.replaceChildren(el("p", { class: "msg bad" }, errText(e))); }
}

function meterCard(m) {
  const s = m.summary;
  const card = el("section", { class: "meter" },
    el("div", { class: "mhead" }, el("h2", {}, m.name), el("span", { class: "sc" }, m.sc_hint)));
  if (s.message_code) {
    card.append(el("p", { class: "cap", style: "margin-top:12px" }, t(s.message_code)));
  } else {
    card.append(
      el("p", { class: "cap", style: "margin-top:14px" }, t("next_cap")),
      el("div", { class: "odorow" }, odometer(s.next_units_estimate), el("span", { class: "unit" }, t("units_word"))),
      el("p", { class: "amt" }, rs(s.next_amount_rough)),
      el("div", { class: "facts" },
        el("div", {}, t("last_bill", { u: s.last_units })),
        el("div", {}, t("daily", { d: s.approx_daily_units }))));
  }
  const box = el("div");
  const chart = trendChart(m);
  if (chart) card.append(chart);
  card.append(
    el("div", { class: "row" },
      el("button", { class: "primary sm", onclick: () => addBill(m) }, "+ " + t("add_bill")),
      el("button", { class: "sm", onclick: () => showExplain(m.id, box) }, t("why"))),
    box);
  const unpaid = m.bills.filter(b => !b.paid_date);
  const paid = m.bills.filter(b => b.paid_date);
  if (unpaid.length) card.append(el("h3", {}, t("unpaid")), ...unpaid.map(b => billRow(b, m.name)));
  if (paid.length) {
    card.append(el("details", { class: "hist" }, el("summary", {}, t("history")), ...paid.map(b => billRow(b, m.name))));
  }
  card.append(el("div", { class: "row" },
    el("button", { class: "sm", onclick: () => editMeter(m) }, t("edit_meter")),
    el("button", { class: "sm danger", onclick: () => {
      if (confirm(t("confirm_delete_meter"))) action(() => send("DELETE", "/meters/" + m.id));
    } }, t("delete_meter"))));
  return card;
}

async function meters() {
  const mine = ++state.seq;
  const d = await loadDash(mine);
  if (!d) return;
  show(
    el("div", { class: "page-head" },
      el("h1", {}, t("meters_title")),
      el("div", { class: "row tight", style: "margin:0" },
        el("button", { class: "primary sm", onclick: addMeter }, "+ " + t("add_meter")),
        el("button", { class: "sm", onclick: pasteSms }, t("paste_sms")))),
    d.meters.length ? d.meters.map(meterCard) : el("p", { class: "muted" }, t("no_meters")),
    d.meters.length ? el("a", { class: "btnlink", href: "/api/export.csv", download: "wattwise-bills.csv" }, t("export_csv")) : null);
  if (!state.rolled && d.meters.length) { rollOdometers(); state.rolled = true; }
}

/* ------------------------------------------------------------- calculator */
function renderCalc(d) {
  const slab = (left, right) => el("div", { class: "slab" }, el("span", {}, left), el("span", {}, right));
  const notes = [el("p", {}, t("calc_note_home"))];
  if (d.units >= 451 && d.units <= 550) notes.push(el("p", {}, t("calc_note_cliff")));
  notes.push(el("p", {}, t("calc_checked", { date: fmtDate(d.checked_on) })));
  return el("div", { style: "margin-top:16px" },
    d.free_used > 0 ? slab(t("calc_free_line", { to: d.free_used }), t("free_word")) : null,
    d.lines.map(l => slab(
      t("calc_line", { from: l.from, to: l.to, units: l.units, rate: l.rate.toFixed(2) }), rs(l.amount))),
    el("div", { class: "total" }, el("span", {}, t("calc_total")), el("b", {}, rs(d.total))),
    d.units > 0 ? el("p", { class: "muted", style: "margin:8px 0 0" }, t("calc_avg", { a: d.avg_per_unit.toFixed(2) })) : null,
    el("div", { class: "note" }, notes));
}

function calculator() {
  ++state.seq;
  const out = el("div");
  const units = el("input", { type: "number", min: "0", max: "20000", step: "1", inputmode: "numeric", required: "" });
  const form = el("form", {},
    el("label", {}, t("calc_units"), units),
    el("button", { class: "primary", type: "submit" }, t("calc_btn")));
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    try { out.replaceChildren(renderCalc(await api("/calc?units=" + Math.floor(Number(units.value))))); }
    catch (e) { out.replaceChildren(el("p", { class: "msg bad" }, errText(e))); }
  });

  const num = (min) => ({ type: "number", min, step: "1", inputmode: "numeric", required: "" });
  const l = { start: el("input", num("0")), cur: el("input", num("0")), days: el("input", { ...num("1"), max: "62" }), lim: el("input", num("1")) };
  const lmsg = el("p", { class: "msg" });
  const lform = el("form", {},
    el("label", {}, t("start_reading"), l.start), el("label", {}, t("current_reading"), l.cur),
    el("label", {}, t("days_passed"), l.days), el("label", {}, t("limit_units"), l.lim),
    el("button", { class: "primary", type: "submit" }, t("check_btn")), lmsg);
  lform.addEventListener("submit", async ev => {
    ev.preventDefault();
    const q = new URLSearchParams({ start_reading: l.start.value, current_reading: l.cur.value,
      days_passed: l.days.value, limit: l.lim.value });
    try {
      const r = await api("/limit-check?" + q);
      lmsg.className = "msg";
      lmsg.textContent = t("limit_result", { used: r.used, projected: r.projected, status: t("lim_" + r.status) });
    } catch (e) { lmsg.className = "msg bad"; lmsg.textContent = errText(e); }
  });

  const a = { w: el("input", num("1")), h: el("input", { ...num("0"), max: "24", step: "0.5" }),
    d: el("input", { ...num("1"), max: "62", value: "60" }), b: el("input", { ...num("0"), max: "20000" }) };
  const amsg = el("p", { class: "msg" });
  const aform = el("form", {},
    el("label", {}, t("app_watts"), a.w), el("label", {}, t("app_hours"), a.h),
    el("label", {}, t("app_days"), a.d), el("label", {}, t("app_base"), a.b),
    el("button", { class: "primary", type: "submit" }, t("app_btn")), amsg);
  aform.addEventListener("submit", async ev => {
    ev.preventDefault();
    try {
      const units = Math.round(Number(a.w.value) * Number(a.h.value) * Number(a.d.value) / 1000);
      const base = Math.floor(Number(a.b.value));
      const [x, y] = await Promise.all([api("/calc?units=" + base), api("/calc?units=" + (base + units))]);
      amsg.className = "msg";
      amsg.replaceChildren(t("app_result", { u: units, c: (y.total - x.total).toLocaleString("en-IN") }),
        el("br"), el("span", { class: "muted" }, t("app_note")));
    } catch (e) { amsg.className = "msg bad"; amsg.textContent = errText(e); }
  });

  show(
    el("div", { class: "page-head" }, el("h1", {}, t("calc_title"))),
    el("section", { class: "card" }, form, out),
    el("section", { class: "card" }, el("h2", {}, t("app_title")), aform),
    el("section", { class: "card" }, el("h2", {}, t("limit_title")), lform));
}

/* ------------------------------------------------------------------- boot */
function setLang(lang) {
  state.lang = lang;
  store("set", "ww_lang", lang);
  document.documentElement.lang = lang;
  document.querySelectorAll("#langBar button").forEach(b =>
    b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
}
$("langBar").addEventListener("click", ev => {
  const b = ev.target.closest("button[data-lang]");
  if (!b) return;
  setLang(b.dataset.lang);
  route();
});
$("acctBtn").addEventListener("click", openAccount);

(async function boot() {
  const saved = store("get", "ww_lang");
  setLang(I18N[saved] ? saved : (navigator.language || "").toLowerCase().startsWith("ta") ? "ta" : "en");
  try { state.user = await api("/me", { silent: true }); } catch { state.user = null; }
  route();
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(() => {});
})();
