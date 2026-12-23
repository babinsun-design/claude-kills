# Babinsun's Claude Skills

Skills for making short videos, motion graphics, 3D animation and geopolitics content with Claude.

This repository is a Claude **plugin marketplace**. You add it once, then install the `babinsun-skills` plugin to get all the skills below.

## What's included

| Skill | What it does |
|---|---|
| `video-studio` | Plans and builds vertical geopolitics short videos, from research to the final MP4 |
| `geopolitics-story-lab` | Story structure, hooks and shot design for geopolitics shorts |
| `channel-style-playbook` | Three short-video formats with script, voice and sound rules |
| `faceless-shorts` | Narrated faceless Shorts, TikToks and Reels in six visual styles |
| `website-video` | Turns a website URL into a 3D-animated promo video |
| `brag` | Makes a short launch video from a project folder or website |
| `motionmaxxing` | Directs and builds motion-graphics films |
| `video-style-extractor` | Studies a reference video and records its style for reuse |
| `blender-3d-polish` | Turns images and clips into textured 3D animation in Blender |
| `blender-3d-characters` | Creates consistent 3D cartoon characters in Blender |
| `office-duo-shorts` | Hinglish Shorts with two 2D office friends in a 3D office |
| `earshot` | Lets Claude check and compare audio |

## Install in Claude (web or desktop)

1. Open **Customize** (on the web: https://claude.ai/customize), then the **Plugins** tab.
2. Click **Add**, choose **Add marketplace**, then **Add from a repository**.
3. Enter `babinsun-design/claude-kills`.
4. In the Plugins tab, open **Discover**, select **babinsun-skills** and click **Add**.

Menu names can change. If yours look different, look for "Add marketplace" on the Plugins page.

If your organization restricts marketplaces, Claude may refuse this repository. Ask your admin.

## Install in Claude Code

Run these commands inside Claude Code:

```
/plugin marketplace add babinsun-design/claude-kills
/plugin install babinsun-skills@babinsun-skills-market
```

## Use a skill

Start a new chat and either:

- describe the task, for example "Make a promo video for https://example.com", or
- type `/` and pick the skill from the list.

If a skill does not run, check that code execution is turned on in your Claude settings.

## What some skills need

Installing the plugin does not install other apps or connect accounts.

| Skill | You may need |
|---|---|
| `blender-3d-polish`, `blender-3d-characters` | Blender and the Blender MCP connection |
| `faceless-shorts` | A computer to run the code on; Zapier only if you want YouTube uploads |
| `motionmaxxing` | An ElevenLabs API key for voice and music (optional) |
| `video-studio` | Video tools, and your own publishing connector if you want to post |

Read a skill's `SKILL.md` before using it, and use your own accounts and keys.

## Update

In Claude Code, run:

```
/plugin marketplace update babinsun-skills-market
```

On web or desktop, use **Update** on the marketplace if it is shown.

## Remove

On web or desktop, open the Plugins tab, find the marketplace, open its menu and choose **Remove**. To remove only the plugin, open it and choose the uninstall option.

In Claude Code, run:

```
/plugin uninstall babinsun-skills@babinsun-skills-market
/plugin marketplace remove babinsun-skills-market
```
