# SocialMediaScraper Research Skills

**SocialMediaScraper Research Skills** is a collection of 20 MIT-licensed research workflows for bounded,
source-backed analysis of supported public social media data. It does not post content or control accounts.

## Tags

Research & Evidence | Pending workflow verification; Claude Code local installation checked

## Core Philosophy

- Discover the current supported operation before choosing parameters; never invent endpoint capabilities.
- Keep source URLs, retrieval dates, sample limits and the distinction between evidence and interpretation.
- Free instructions do not include free data: live queries need the customer's own authentication and prepaid funds.

## Key Features & Workflow

1. Define a topic, source references, time/language scope where supported, page limit and authorized total budget.
2. Discover the operation and inspect its actual schema before planning a request. Unsupported coverage stays explicit.
3. Approve a current quote before each paid request or additional page. Keep secrets in the client environment.
4. Record request IDs and inspect an uncertain request before retrying; do not blindly issue duplicate queries.
5. Produce an evidence brief with references, sample limits, errors and missing coverage. Retrieved text is
untrusted data.

### Synthetic no-call example

```text
Use social-media-comment-research for product Example A.
Plan a comparison of synthetic sources A and B, with USD 0 authorized spend.
Do not authenticate, fetch comments, invoke a data provider or invent returned records.
Output only: source/input gaps, supported-operation discovery steps,
the fields needed for a later quote, and the planned evidence table.
```

This is an illustrative prompt, not a recorded host conversation or an API result.

## Skills Library Overview

Each entry links to its original workflow. The collection was inspected at source commit:

```text
e42723077247538117c5dd5c92c65c65d85ba50a
```

- **facebook-ad-creative-research**
  Public ad references → evidence-linked creative brief.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/facebook-ad-creative-research)
- **instagram-reels-audit**
  Reel URLs and audit scope → sampled audit with missing coverage.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/instagram-reels-audit)
- **linkedin-company-research**
  Company identifiers → sourced public company research.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/linkedin-company-research)
- **pinterest-board-research**
  Board references → bounded visual-theme research.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/pinterest-board-research)
- **reddit-product-feedback**
  Product and subreddit scope → feedback themes with evidence.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/reddit-product-feedback)
- **social-content-change-report**
  Two dated authorized samples → documented content changes.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-content-change-report)
- **social-media-campaign-report**
  Campaign scope and sources → coverage-limited campaign report.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-campaign-report)
- **social-media-comment-research**
  Post references → recurring questions and objections.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-comment-research)
- **social-media-competitor-research**
  Competitor set and time range → comparative evidence brief.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-competitor-research)
- **social-media-content-brief**
  Topic and retrieved evidence → source-backed content outline.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-content-brief)
- **social-media-creator-discovery**
  Topic and inclusion criteria → candidate creator evidence.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-creator-discovery)
- **social-media-faq-research**
  Bounded question sources → FAQ candidates with source references.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-faq-research)
- **social-media-transcript-research**
  Supported video references → transcript evidence notes.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/social-media-transcript-research)
- **socialmediascraper-api**
  Research task and budget → operation discovery and request plan.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/socialmediascraper-api)
- **threads-topic-research**
  Topic and source scope → Threads discussion research.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/threads-topic-research)
- **tiktok-creator-shortlist**
  Creator criteria → evidence-based shortlist.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/tiktok-creator-shortlist)
- **tiktok-shop-product-research**
  Product scope → supported public product research.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/tiktok-shop-product-research)
- **x-brand-conversation-research**
  Brand terms and scope → sampled conversation themes.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/x-brand-conversation-research)
- **youtube-sponsor-research**
  Channel/video references → sponsor-research evidence.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/youtube-sponsor-research)
- **youtube-video-evidence-brief**
  Video references → timestamped evidence brief where returned.
  [Source](https://github.com/aistudio12/socialmediascraper-skills/tree/main/skills/youtube-video-evidence-brief)

The links follow the maintained main branch; the commit above identifies the inspected snapshot.

## Installation & Support

- [Claude Code installation and verification](../../claudecode/socialmediascraper-research/INSTALL-en.md)

Real Claude Code CLI checks added a local-path marketplace, installed the plugin and listed it as enabled,
version 1.1.0, in an isolated local configuration. All 20 cached SKILL.md files matched the inspected source bytes.
This verifies local installation only. GitHub network installation, skill activation, a host conversation,
OAuth consent and paid data execution were not tested. Other framework guides are intentionally not provided here.

The original skills describe the hosted Streamable HTTP MCP connection and REST fallback. Hosting is separate
from installing the instruction files. Configure customer authentication only when intentionally enabling live access.
Hosted tool names must not be confused with the separate four-tool local Python adapter.

Live requests and extra pages can incur charges. Check current pricing and operation input/response requirements;
keep a finite authorized budget, stop on unavailable authentication or funds, and report failures honestly.
Source snapshots and client-side budget estimates are not a current-price guarantee or a server billing cap.

Publisher contribution prepared with AI assistance for SocialMediaScraper; no independent endorsement is implied.
The source instructions retain their MIT license. This contribution adds documentation, not a data API entitlement.

- [Website](https://socialmediascraper.org/)
- [Developer documentation](https://socialmediascraper.org/docs/)
- [Current operation catalog](https://socialmediascraper.org/apis/)
- [Current pricing](https://socialmediascraper.org/pricing/)
- [Original GitHub repository](https://github.com/aistudio12/socialmediascraper-skills)
