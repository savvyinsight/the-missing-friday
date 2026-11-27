"use strict";

const byId = id => document.getElementById(id);
const exhibits = museum.exhibits;
const choiceNames = ["A", "B", "C"];
const storeKey = "missing-friday.visited.v1";
const dateFormatter = options => new Intl.DateTimeFormat("en-GB", { ...options, timeZone: "UTC" });
const weekday = dateFormatter({ weekday: "long" });
const month = dateFormatter({ month: "long" });
const shortDate = dateFormatter({ day: "numeric", month: "short", year: "numeric" });
const dateChoice = dateFormatter({ weekday: "long", day: "numeric", month: "long" });
const compactDate = dateFormatter({ month: "short", day: "numeric" });
let current;
let afterTick = false;
let answered = false;
let reviewed = new Set();

try {
  const saved = JSON.parse(localStorage.getItem(storeKey) || "[]");
  if (Array.isArray(saved)) reviewed = new Set(saved.filter(slug => exhibits.some(item => item.slug === slug)));
} catch { /* The museum also runs with browser storage disabled. */ }

function wallDate(iso) {
  // The catalogue stores historical wall readings. UTC here preserves those
  // digits while formatting names, independently of the visitor's time zone.
  return new Date(iso.slice(0, 19) + "Z");
}

function choiceLabel(item, iso) {
  if (item.format === "date") return dateChoice.format(wallDate(iso));
  const time = iso.slice(11, 19);
  if (item.format === "datetime") return compactDate.format(wallDate(iso)) + " · " + time;
  return time;
}

function element(tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text;
  return node;
}

function renderIndex() {
  const list = byId("index-list");
  list.replaceChildren();
  exhibits.forEach((item, index) => {
    const row = document.createElement("li");
    const link = element("a", "index-entry", "");
    link.href = "#" + item.slug;
    if (item === current) link.setAttribute("aria-current", "page");
    const number = element("span", "index-number", String(index + 1).padStart(2, "0"));
    const label = document.createElement("span");
    label.append(element("span", "index-place", item.place), element("span", "index-date", shortDate.format(wallDate(item.before))));
    const mark = reviewed.has(item.slug) ? "✓" : "↗";
    const arrow = element("span", "index-arrow", mark);
    arrow.setAttribute("aria-hidden", "true");
    link.setAttribute("aria-label", item.place + ", " + item.country + (reviewed.has(item.slug) ? ", reviewed" : ""));
    link.append(number, label, arrow);
    link.addEventListener("click", event => {
      if (location.hash === link.hash && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
        event.preventDefault();
        showExhibit(item, true);
      }
    });
    row.append(link);
    list.append(row);
  });
  byId("progress").textContent = reviewed.size + " of " + exhibits.length + " explored";
}

function renderClock() {
  const iso = afterTick ? current.after : current.before;
  const date = wallDate(iso);
  byId("calendar-day").textContent = String(date.getUTCDate()).padStart(2, "0");
  byId("calendar-month").textContent = month.format(date);
  byId("calendar-year").textContent = date.getUTCFullYear();
  byId("calendar-weekday").textContent = weekday.format(date);
  byId("clock").textContent = iso.slice(11, 19);
  byId("phase").textContent = afterTick ? "After the tick" : "Before the tick";
  byId("toggle-clock").hidden = !answered;
  byId("toggle-clock").textContent = afterTick ? "See before" : "See after";
}

function showExhibit(item, focus) {
  current = item;
  answered = false;
  afterTick = false;
  const index = exhibits.indexOf(item);
  document.title = item.place + " · The Missing Friday";
  document.querySelector(".artifact").dataset.color = item.color;
  byId("exhibit").hidden = false;
  byId("exhibit").setAttribute("aria-labelledby", "question");
  byId("exhibit-number").textContent = "Exhibit " + String(index + 1).padStart(2, "0") + " / " + String(exhibits.length).padStart(2, "0");
  byId("zone").textContent = item.zone;
  byId("location").textContent = item.place + " · " + item.country;
  byId("question").textContent = item.title;
  byId("prompt").textContent = item.prompt;
  byId("question").hidden = false;
  byId("prompt").hidden = false;
  byId("choices").hidden = false;
  byId("reveal").hidden = true;
  byId("share-status").textContent = "";
  byId("choices").replaceChildren();
  item.choices.forEach((iso, i) => {
    const button = element("button", "choice", "");
    button.type = "button";
    const letter = element("span", "choice-letter", choiceNames[i]);
    letter.setAttribute("aria-hidden", "true");
    button.append(letter, document.createTextNode(choiceLabel(item, iso)));
    button.addEventListener("click", () => reveal(iso));
    byId("choices").append(button);
  });
  renderClock();
  renderIndex();
  if (focus) {
    byId("question").focus({ preventScroll: true });
    byId("exhibit").scrollIntoView({ block: "start" });
  }
}

function reveal(choice) {
  const answer = current.after.slice(0, 19);
  const isCorrect = choice === answer;
  answered = true;
  afterTick = true;
  reviewed.add(current.slug);
  try { localStorage.setItem(storeKey, JSON.stringify([...reviewed])); } catch { /* Session progress still works. */ }
  renderClock();
  renderIndex();
  byId("question").hidden = true;
  byId("prompt").hidden = true;
  byId("choices").hidden = true;
  byId("reveal").hidden = false;
  byId("exhibit").setAttribute("aria-labelledby", "reveal-title");
  byId("verdict").textContent = isCorrect ? "Correct · " + choiceLabel(current, answer) : "Your guess · " + choiceLabel(current, choice);
  byId("reveal-title").textContent = current.reveal;
  byId("story").textContent = current.story;
  byId("lesson").textContent = current.lesson;
  byId("source").href = "https://github.com/eggert/tz/blob/" + museum.release + "/" + current.source;
  const download = byId("download");
  download.download = current.slug + ".py";
  // A local file may have an opaque origin. Embed its small test for offline saves.
  download.href = localFile
    ? "data:text/plain;charset=utf-8," + encodeURIComponent(museum.checks[current.slug])
    : "checks/" + download.download;
  const next = exhibits[exhibits.indexOf(current) + 1];
  byId("next").href = next ? "#" + next.slug : "#collection";
  byId("next").textContent = next ? "Next exhibit →" : "Return to index ↓";
  byId("reveal-title").setAttribute("aria-describedby", "verdict");
  byId("reveal-title").focus({ preventScroll: true });
}

function followHash() {
  const slug = location.hash.slice(1);
  const item = exhibits.find(entry => entry.slug === slug);
  if (item) showExhibit(item, true);
  else if (slug === "collection") byId("collection-title").focus({ preventScroll: true });
  else if (!slug) showExhibit(exhibits[0], false);
}

byId("toggle-clock").addEventListener("click", () => {
  afterTick = !afterTick;
  renderClock();
});
byId("retry").addEventListener("click", () => showExhibit(current, true));

const localFile = location.protocol === "file:";
if (localFile) byId("share").textContent = "Copy exhibit ID";
byId("share").addEventListener("click", async () => {
  const link = new URL(location.href);
  link.hash = current.slug;
  const value = localFile ? link.hash : link.href;
  try {
    await navigator.clipboard.writeText(value);
    byId("share-status").textContent = localFile ? "ID copied." : "Link copied.";
  } catch {
    byId("share-status").textContent = value;
  }
});

showExhibit(exhibits.find(item => "#" + item.slug === location.hash) || exhibits[0], false);
window.addEventListener("hashchange", followHash);
