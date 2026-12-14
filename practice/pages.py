"""Build static progress and explanation pages from successful results."""

import json
import os
import shutil
import subprocess
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from functools import cache
from math import floor
from html import escape
from urllib.request import Request, urlopen

from .check import ROOT, Result, render
from .labels import TEXT


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).splitlines()


class GitHubHistory:
    def __init__(self):
        self.repository = os.environ["GITHUB_REPOSITORY"]
        self.base = os.environ["GITHUB_REF_NAME"]
        self.api = os.environ.get("GITHUB_API_URL", "https://api.github.com")
        self.token = os.environ["GH_TOKEN"]

    @cache
    def merged_pr(self, commit):
        page = 1
        while True:
            url = f"{self.api}/repos/{self.repository}/commits/{commit}/pulls"
            request = Request(f"{url}?per_page=100&page={page}", headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
            })
            with urlopen(request, timeout=20) as response:
                pulls = json.load(response)
                has_next = 'rel="next"' in response.headers.get("Link", "")

            for pull in pulls:
                base = pull["base"]
                if (pull["merged_at"] and pull["merge_commit_sha"] == commit
                        and base["ref"] == self.base
                        and base["repo"]["full_name"] == self.repository):
                    return pull
            if not has_next:
                return None
            page += 1

    def solver(self, problem):
        paths = [f"problems/{problem}/{file}" for file in ("solution.py", "explanation.tex")]
        commits = git("log", "--first-parent", "--reverse", "--format=%H", "--", *paths)
        for commit in commits:
            _, *parents = git("rev-list", "--parents", "-n", "1", commit)[0].split()
            if parents:
                changed = git("diff", "--name-only", "--no-renames", parents[0], commit, "--", *paths)
            else:
                changed = git("diff-tree", "--root", "-r", "--no-commit-id", "--name-only",
                              commit, "--", *paths)
            if set(paths).issubset(changed):
                pull = self.merged_pr(commit)
                if pull:
                    return pull
        return None


VIETNAM = timezone(timedelta(hours=7))
DIFFICULTY = {"Dễ": "easy", "Trung bình": "medium", "Khó": "hard"}


@dataclass(frozen=True)
class Exercise:
    title: str
    slug: str
    result: Result | None = None
    pull: dict | None = None
    week: int | None = None
    difficulty: str = ""
    external_url: str = ""
    leetcode: str = ""
    english_title: str = ""

    @property
    def status(self):
        if self.pull:
            return "done"
        if self.result and self.result.status == "passed":
            return "tested"
        return "pending" if self.result else "planned"

    @property
    def href(self):
        return f"problems/{self.slug}.html" if self.result else self.external_url

    def name(self, language):
        return (self.english_title or self.title) if language == "en" else self.title


def exercise_list(results, history):
    submissions = {}
    for result in results:
        pull = history.solver(result.problem) if history and result.status == "passed" else None
        english = ROOT / "problems" / result.problem / "problem.en.md"
        title = english.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").strip() if english.is_file() else ""
        submissions[result.problem] = Exercise(
            result.title, result.problem, result=result, pull=pull, english_title=title
        )

    roadmap = json.loads((ROOT / "roadmap.json").read_text(encoding="utf-8"))
    planned = []
    for entry in roadmap:
        if "url" not in entry:
            continue
        slug = f"{int(entry['id']):04d}-{entry['url'].rstrip('/').rsplit('/', 1)[-1]}"
        submission = submissions.pop(slug, None)
        planned.append(Exercise(
            submission.title if submission else entry["title"], slug,
            result=submission.result if submission else None,
            pull=submission.pull if submission else None,
            week=entry["week"],
            difficulty=DIFFICULTY.get(entry["difficulty"], ""),
            external_url=entry["url"],
            leetcode=entry["id"],
            english_title=(submission.english_title or entry["title"]) if submission else entry["title"],
        ))
    return [*submissions.values(), *planned]


def date_in_vietnam(value):
    return datetime.fromisoformat(value).astimezone(VIETNAM)


def display_time(value, language):
    local = date_in_vietnam(value)
    pattern = "%d/%m/%Y %H:%M" if language == "vi" else "%b %d, %Y %H:%M"
    return f'<time datetime="{escape(value, quote=True)}">{local.strftime(pattern)}</time>'


def pr_link(pull):
    href = escape(pull["html_url"], quote=True)
    return f'<a href="{href}">PR #{int(pull["number"])}</a>'


def solver(pull):
    return f'<strong>@{escape(pull["user"]["login"])}</strong>'


def document(title, body, language, route, page, math=False):
    text = TEXT[language]
    prefix = "../" if page == "detail" else ""
    assets = prefix + ("../" if language == "en" else "")
    alternate = "en" if language == "vi" else "vi"
    alternate_href = assets + ("en/" if alternate == "en" else "") + route
    switch = []
    for code, label in (("vi", "Tiếng Việt"), ("en", "English")):
        if code == language:
            switch.append(f'<span lang="{code}" aria-current="true">{code.upper()}<span class="sr-only"> {label}</span></span>')
        else:
            switch.append(
                f'<a data-locale href="{alternate_href}" hreflang="{code}" lang="{code}"'
                f' aria-label="{label}">{code.upper()}</a>'
            )
    nav = []
    for key, file in (("overview", "index.html"), ("problems", "problems.html")):
        current = ' aria-current="page"' if key == page else ""
        nav.append(f'<a class="top-link" href="{prefix}{file}"{current}>{text[key]}</a>')

    math_scripts = (
        f'<script src="{assets}math.js"></script>'
        '<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>'
        if math else ""
    )
    return f"""<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy"
        content="default-src 'none'; script-src 'self' https://cdn.jsdelivr.net;
                 style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;
                 font-src 'self' https://fonts.gstatic.com https://cdn.jsdelivr.net;
                 img-src 'self' data:; base-uri 'none'; form-action 'none'">
  <title>{escape(title)} · Data Algo</title>
  <link rel="alternate" hreflang="{alternate}" href="{alternate_href}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&amp;family=DM+Sans:wght@400..700&amp;display=swap">
  <link rel="stylesheet" href="{assets}style.css">
  <script defer src="{assets}site.js"></script>
  {math_scripts}
</head>
<body>
  <a class="skip" href="#main">{text['skip']}</a>
  <header class="topbar">
    <div class="shell topbar-inner">
      <a href="{prefix}index.html" class="brand"><span class="brand-mark" aria-hidden="true">&gt;_</span> Data Algo</a>
      <nav class="site-nav" aria-label="{text['navigation']}">{''.join(nav)}</nav>
      <nav class="language-switch" aria-label="{text['language']}">{''.join(switch)}</nav>
    </div>
  </header>
  <main id="main" class="shell" tabindex="-1">{body}</main>
</body>
</html>
"""


def badge(item, text):
    return f'<span class="badge badge-{item.status}">{text[item.status]}</span>'


def stats(item, text):
    if item.result and item.result.status == "passed":
        return f'{item.result.passed}/{item.result.total} {text["tests_unit"]}'
    return text["not_run"]


def problem_info(item, text):
    if item.week is None:
        return item.slug
    parts = [f"#{item.leetcode}", text["week"].format(week=item.week)]
    if item.difficulty:
        parts.append(text[item.difficulty])
    return " · ".join(parts)


def problem_detail(item, language, route):
    text = TEXT[language]
    result = item.result
    folder = ROOT / "problems" / item.slug
    statement_path = folder / "problem.en.md"
    translated = language == "en" and statement_path.is_file()
    statement = render(
        statement_path if translated else folder / "problem.md", "markdown", omit_title=True
    )
    if language == "en" and not translated:
        statement = f'<p class="original-note">{text["original"]}</p><div lang="vi">{statement}</div>'
    explanation = ""
    explanation_link = ""
    if result.latex:
        latex = result.latex_en if language == "en" else result.latex
        if not latex:
            latex = f'<p class="original-note">{text["original"]}</p><div lang="vi">{result.latex}</div>'
        explanation = f'<article class="reading" id="explanation"><h2>{text["explanation"]}</h2>{latex}</article>'
        explanation_link = f'<a href="#explanation">{text["explanation"]} <span aria-hidden="true">↓</span></a>'
    metadata = f'<dt>Pull request</dt><dd>{text["no_pr"]}</dd>'
    zone = ""
    if item.pull:
        dates = "".join(
            f'<dt>{text[label]}</dt><dd>{display_time(item.pull[field], language)}</dd>'
            for label, field in (("opened", "created_at"), ("merged", "merged_at"))
            if item.pull.get(field)
        )
        metadata = (
            f'<dt>{text["solver"]}</dt><dd>{solver(item.pull)}</dd>'
            f'<dt>Pull request</dt><dd>{pr_link(item.pull)}</dd>{dates}'
        )
        zone = f'<p class="zone-note">{text["zone"]}</p>'
    title = item.name(language)
    body = f"""
    <div class="detail-header">
      <a class="back-link" href="../problems.html"><span aria-hidden="true">←</span> {text["all_problems"]}</a>
      <h1>{escape(title)}</h1>
      <nav class="detail-nav" aria-label="{text["contents"]}">
        <a href="#statement">{text["statement"]} <span aria-hidden="true">↓</span></a>
        {explanation_link}
      </nav>
    </div>
    <div class="detail-grid">
      <div class="reading-column">
        <section class="reading" id="statement"><h2>{text["statement"]}</h2>{statement}</section>
        {explanation}
      </div>
      <aside class="detail-aside" aria-label="{text["submission"]}">
        <section class="side-panel">
          <h2>{text["submission"]}</h2>
          <dl>
            <dt>{text["status"]}</dt><dd>{badge(item, text)}</dd>
            <dt>{text["testing"]}</dt><dd>{stats(item, text)}</dd>
            {metadata}
          </dl>
          {zone}
        </section>
      </aside>
    </div>
    """
    return document(title, body, language, route, "detail", math=bool(result.latex))


def problems_page(items, language):
    text = TEXT[language]
    rows = []
    for item in items:
        title = escape(item.name(language))
        search_names = escape(f"{item.title} {item.english_title}", quote=True)
        info = escape(problem_info(item, text))
        metadata = (
            f'<span class="row-meta">{solver(item.pull)} · {pr_link(item.pull)}</span>'
            if item.pull else ""
        )
        rows.append(f"""
          <li class="problem-row" data-problem data-status="{item.status}" data-search="{search_names}">
            <div class="problem-name">
              <span class="problem-mark" aria-hidden="true">[ ]</span>
              <div><h2>{title}</h2><code>{info}</code></div>
            </div>
            <p class="test-count">{stats(item, text)}</p>
            <div class="row-state">{badge(item, text)}{metadata}</div>
            <a class="open-problem" href="{escape(item.href, quote=True)}">
              {text["open"]}<span class="sr-only"> {title}</span> <span aria-hidden="true">↗</span>
            </a>
          </li>
        """)
    body = f"""
    <div class="list-title"><h1>{text["problems"]}</h1></div>
    <form class="problem-filters" data-filters hidden>
      <label for="search">{text["search"]}
        <input type="search" id="search" placeholder="{text["search_hint"]}">
      </label>
      <label for="status">{text["status"]}
        <select id="status">
          <option value="all">{text["all"]}</option>
          <option value="remaining">{text["remaining"]}</option>
          <option value="done">{text["done"]}</option>
        </select>
      </label>
    </form>
    <p class="results-count" role="status" data-count="{text["count"]}"></p>
    <div class="problem-list">
      <div class="list-head" aria-hidden="true">
        <span>{text["name"]}</span><span>{text["testing"]}</span><span>{text["status"]}</span>
      </div>
      <ul role="list">{''.join(rows)}</ul>
      <p class="empty-state" data-empty hidden>{text["no_results"]}</p>
    </div>
    """
    return document(text["problems"], body, language, "problems.html", "problems")


def week_start(day):
    return day - timedelta(days=day.weekday())


def overview(items, language, preview):
    text = TEXT[language]
    completed = [item for item in items if item.pull]
    remaining = [item for item in items if not item.pull]
    current = week_start(datetime.now(VIETNAM).date())
    weeks = [current - timedelta(weeks=offset) for offset in reversed(range(8))]
    counts = Counter(
        week_start(date_in_vietnam(item.pull["merged_at"]).date()) for item in completed
    )
    scale = max(1, *(counts[week] for week in weeks))
    chart = "".join(
        f'<li><span class="bar-count">{counts[week]}</span>'
        f'<span class="bar-track" aria-hidden="true" style="--fill:{floor(100 * counts[week] / scale)}%">'
        '<span class="bar-fill"></span></span>'
        f'<time datetime="{week.isoformat()}">{week.strftime("%d/%m" if language == "vi" else "%m/%d")}</time></li>'
        for week in weeks
    )
    events = [
        (date_in_vietnam(item.pull[field]), item, label, field)
        for item in completed
        for label, field in (("opened", "created_at"), ("merged", "merged_at"))
        if item.pull.get(field)
    ]
    events.sort(key=lambda entry: entry[0], reverse=True)
    log = "".join(
        f'<li><div><p><strong>{text[label]}</strong> · {pr_link(item.pull)} · {solver(item.pull)}</p>'
        f'<a href="{item.href}">{escape(item.name(language))}</a></div>'
        f'{display_time(item.pull[field], language)}</li>'
        for _, item, label, field in events[:10]
    )
    activity = (
        f'<p class="zone-note">{text["zone"]}</p><ol class="activity-log">{log}</ol>'
        if log else f'<p class="empty-state">{text["no_activity"]}</p>'
    )
    upcoming = "".join(
        f'<li><a href="{escape(item.href, quote=True)}">{escape(item.name(language))}'
        '<span aria-hidden="true">↗</span></a>'
        f'<small>{escape(problem_info(item, text))}</small></li>'
        for item in remaining[:4]
    )
    next_problems = (
        f'<ol class="upcoming-list">{upcoming}</ol><a class="secondary-link"'
        f' href="problems.html?status=remaining">{text["see_remaining"]} <span aria-hidden="true">→</span></a>'
        if upcoming else f'<p class="empty-state">{text["all_done"]}</p>'
    )
    preview_note = f'<p class="preview-note">{text["preview"]}</p>' if preview else ""
    body = f"""
    <div class="overview">
      <div class="intro">
        <h1>{text["hero"]}</h1>
        {preview_note}
      </div>
      <section class="progress-card" aria-labelledby="progress-label">
        <h2 id="progress-label">{text["progress"]}</h2>
        <p class="progress-number">{len(completed)}<span> / {len(items)}</span></p>
        <progress aria-labelledby="progress-label" value="{len(completed)}" max="{len(items)}"></progress>
      </section>
    </div>
    <dl class="overview-metrics">
      <div><dt>{text["remaining"]}</dt><dd>{len(remaining)}</dd></div>
      <div><dt>{text["this_week"]}</dt><dd>{counts[current]}</dd></div>
    </dl>
    <div class="overview-panels">
      <section class="dashboard-panel frequency-panel" aria-labelledby="frequency-title">
        <h2 id="frequency-title">{text["frequency"]}</h2>
        <p class="panel-caption" id="frequency-caption">{text["last_weeks"]}</p>
        <ol class="activity-chart" aria-labelledby="frequency-caption">{chart}</ol>
      </section>
      <section class="dashboard-panel activity-panel" aria-labelledby="activity-title">
        <h2 id="activity-title">{text["recent"]}</h2>
        {activity}
      </section>
      <section class="dashboard-panel next-panel" aria-labelledby="next-title">
        <h2 id="next-title">{text["next"]}</h2>
        {next_problems}
      </section>
    </div>
    """
    return document(text["overview"], body, language, "index.html", "overview")


def build_site(results, destination, github=False):
    history = GitHubHistory() if github else None
    items = exercise_list(results, history)
    destination.mkdir(parents=True, exist_ok=True)
    for file in ("style.css", "math.js", "site.js"):
        shutil.copyfile(ROOT / "site" / file, destination / file)

    for language in TEXT:
        folder = destination if language == "vi" else destination / language
        details = folder / "problems"
        details.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(overview(items, language, not github), encoding="utf-8")
        (folder / "problems.html").write_text(problems_page(items, language), encoding="utf-8")
        for item in items:
            if item.result:
                route = f"problems/{item.slug}.html"
                (folder / route).write_text(problem_detail(item, language, route), encoding="utf-8")
    print(f"Pages artifact: {destination}")
