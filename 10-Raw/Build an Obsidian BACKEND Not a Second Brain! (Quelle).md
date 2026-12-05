---
title: "Build an Obsidian BACKEND Not a Second Brain!"
source: "https://www.youtube.com/watch?v=4z2i6UsQG1k&list=PLh7JnnxvgaumZLPmxQJvzTO351VwGV9P-&index=34"
author:
  - "[[Eric Michaud]]"
published: 2026-10-22
created: 2026-12-05
description: "Build Your AI system → https://www.skool.com/easymachineaiTry The EMAI HQ Demo: https://hq.easymachineai.comGet The Resources: http://www.easymachineai.com/linksMost second brains need you to fee"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=4z2i6UsQG1k)

Build Your AI system → https://www.skool.com/easymachineai  
  
Try The EMAI HQ Demo: https://hq.easymachineai.com  
Get The Resources: http://www.easymachineai.com/links  
  
Most second brains need you to feed them forever. Mine feeds me.  
My whole day runs on Obsidian: plain markdown files, no database, no cloud. Scripts fill in my numbers every morning, my AI agents log their own work, and a custom front end sits on top showing what needs me today. Here's how it works and how to build your own.  
  
TIMESTAMPS  
\[0:00\] How to use Obsidian as a backend (not a second brain)  
\[0:49\] Is Obsidian just text files? Yes, and that's the point  
\[1:19\] Should AI edit your notes? Split your vault: human vs machine  
\[2:16\] What is an AGENTS.md file? (Claude Code, Codex)  
\[2:33\] How to make AI agents log their work in Obsidian  
\[2:51\] How to auto-fill Obsidian properties with API data  
\[3:40\] Can Obsidian be a database? Daily notes + front matter  
\[4:18\] Why too much context makes AI agents worse  
\[4:43\] How AI agents get better every run (vault map + findings)  
\[5:28\] Can you build a custom app on top of Obsidian?  
\[6:11\] How an AI dashboard picks your highest-leverage tasks  
\[6:59\] How to research YouTube comments with AI agents  
\[7:20\] The 3 things that make an Obsidian backend work  
\[7:49\] How to get this Obsidian app  
  
\================================  
Why watch? I run Easy Machine AI, and I built my AI automation business to consistent five figures monthly by learning to build my own tools instead of renting broken ones. This channel is about real developer workflows, live builds, and skipping the hype so you can ship faster. Stop getting held hostage by basic chatbots and build custom AI systems that actually give you real leverage.  
  
🛠️ Tools & Tech Stack Discussed:  
Codex  
Claude Code  
GitHub CLI  
Google Workspace CLI  
Obsidian Skills Repo (by Quipano)  
Superpowers  
Browser Harness (Browser-Use)  
Huashu Design  
FFmpeg  
Supabase  
  
#PiAgent #ClaudeCode #Codex #Obsidian #AIAgents

## Transcript

### How to use Obsidian as a backend (not a second brain)

**0:00** · What you are looking at right now is the front end operating system I use to run everything day-to-day. It's got what I'm doing, my numbers across every platform, my projects, my agents, the activity log, absolutely everything. It's all just running on Obsidian. There's no database, no cloud provider, none of that. It's just plain files sitting on my desktop. When most people think Obsidian, they think, you know, note-taking app, second brain, PKM, that kind of thing. You collect all of this information and never touch it ever again. And that's the problem with a lot of second brain setups, right? You feed it every day all these different inputs forever. Obsidian can be a lot more than that. It is a crazy extensible program.

**0:33** · So, instead of having all this information just collect dust, I want to show you how you can turn it into a back end that feeds you instead. So, I'll show you how mine works cuz it's a lot simpler than you might think. And once you see it, it'll change how you view Obsidian. Oh, and make sure you stick around till the end because I show you how to get this exact app for yourself.

### Is Obsidian just text files? Yes, and that's the point

**0:49** · For housekeeping and to address the Obsidian critics, yes, Obsidian is just text files. And yes, the vault is just a folder. If I click on Obsidian, there's a file explorer right there, and that's it. Just cuz that's really all it is.

**1:00** · But, it's honestly a really good thing because I own all of it. Nobody takes any of it away, and anything I use can read and write to these plain text files, whether it's Claude Code, Codex, Pi, Hermes, or something new that comes out next week. I don't have to ever export my memories or my chat history.

**1:15** · Nothing's locked behind a subscription.

**1:16** · It's all mine, and it's all in one spot.

**1:18** · The way I like to use it is kind of a hybrid of traditional note-taking apps like Evernote or whatever it was you were using and my AI agents working in the same place. With that, I think it's incredibly important to keep your ideas and the robot ideas totally separate because AI has a really bad habit of consolidating and summarizing things that you might not want summarized. And you never really know if it's capturing your intent or just what it thinks your intent is. So, I draw a hard line where my vault is split into human and machine, okay? So, the human side is my side, my ideas, my context exactly as I intended them to be.

### Should AI edit your notes? Split your vault: human vs machine

**1:49** · So, daily notes, tasks, projects, people, my context. The agent can move things around and copy, but it's not allowed to write or edit anything on the human side of the vault.

**1:59** · Machine is obviously the robot side and it can go nuts. It's got all the permissions it needs. It can write, read, edit. I don't really care. It can make a giant mess on the machine folder.

**2:07** · So, this is really where all its outputs go. So, scripts, logs, research, workflows, that lives in there and it just does its own thing and I don't really mind too too much. At the root of every folder in the vault, including the vault itself, there is an agent.md file and it's really just the instruction manual for that section, okay? What it can and can't touch, how to use this particular section. Just getting the agent caught up on exactly like what's going on in this section. Here are the ground rules. Here's how we play in this sandbox. And there's a couple rules that make the entire thing work for me.

### What is an AGENTS.md file? (Claude Code, Codex)

### How to make AI agents log their work in Obsidian

**2:33** · The entire mechanic is based around the markdown files that Obsidian uses naturally and the biggest single instruction that my agents have is to log everything they do into today's daily note. So, that the agent is the one filling in what it did and I'm not like journaling and going back over everything every single time. It fills in itself. But, if you look up here at the top at the properties, this is a markdown front matter and we've done something similar to the auto logging with the metrics to get filled in here.

### How to auto-fill Obsidian properties with API data

**2:57** · So, every platform I use has its own little collector script, right? So, YouTube comes in through its official API, school, Instagram, TikTok, all my social medias, all my inputs, essentially, right? They run on a schedule and then just fill in their different values into these front matters, which makes things a lot easier because I don't have to go and log this all myself. It just pulls in through the API call and it also means that the exact same data is being collected the exact same way every single day and it doesn't go through AIs like probabilistic filters.

**3:24** · So, the nice thing is I can open up my daily note at any point in time and the metrics are already there. I've already got a snapshot of absolutely everything I want to keep track of that's publicly available, at least, and I don't have to worry about my AI agents getting like up to date first. Okay, so, if you think of every one of those daily notes as a column and every one of those front matter properties as a row, Obsidian stops looking like a silly note-taking app and turns into a full-on back-end database.

### Can Obsidian be a database? Daily notes + front matter

**3:48** · And the cool part about adding AI to this as well as every one of those automatically logged activities can also roll up and do the exact same thing over time. And that is the payoff, the point of this entire video, is that once your data looks like that, you can build anything on top of it. And that's what's really exciting. So, I'll give you a couple examples because I've got two things on top of this that work for me practically. First thing I want to talk about is the AI agents and how they work inside the structure, how they roll up all these different historical notes and turn it into something super valuable.

**4:17** · The mistake a lot of people make with their agents inside these different second brain vault structures is they dump the entire context into every chat, right? Whether it's intentional or not, maybe they think that like more context means a better answer. What it actually does is it just drowns the agent. It's exactly the same as handing somebody a stack of reference materials, right?

### Why too much context makes AI agents worse

**4:36** · You're going to get like the beginning and the end parts, maybe, but all the middle bits just get kind of lost. It's too much information. Agents are exactly the same. That's why the agents file at the top of every folder is so important.

### How AI agents get better every run (vault map + findings)

**4:45** · Like your AI will go in and read the vault map, essentially, like the TLDR, and understand exactly how to use each folder, and it doesn't have to look through everything. Then, when it gets to that folder, it'll read exactly the context it needs for the task from the agents file. So, it'll pull in the workflow, the daily note, it'll get the context it needs, and know what it needs to actually achieve that goal because you've got a map there for it. Like take my little animated reels, for example, right? That folder has all of the assets and instructions it needs to make one, but what makes it really cool is that every time we make one, we write notes.

**5:16** · Um performance numbers, which topics hit, which gags worked, like It tracks what we've done already. That all goes into a findings file that the agent has to learn from before the next run. So, it's not just like here's a workflow to make a short, it's here's the workflow, here's where we're at, and here's everything we learned from doing this a bajillion times in the past. So, every short gets better than the last one. This structure alone has been like super helpful, right? Like my agents are always getting better. It's given me clarity and perspective on what I should be doing. If you stopped here, that's fine.

### Can you build a custom app on top of Obsidian?

**5:44** · Like you could just run this in Obsidian or in Claude code or whatever with just the terminal. I spent a long time just using the terminal like that as well. Basically just like Claude code in my pie harness in there, but I kind of wanted something cooler \[laughter\] and something easier to work out of. And this is the front end that you saw at the top. I took a lot of cues from the original Apple Music app. I don't know if you guys remember, but like you were like scrolling through album covers and stuff or like PS5, Steam OS, really UX forward applications and I put it into my own thing. I'm like more inclined to use something if it looks cool.

### How an AI dashboard picks your highest-leverage tasks

**6:14** · This is doing all the same things we were doing in the terminal. Like it's reading the same markdown files, it's running the same scripts, it's got the same connections. This is just cool cuz you can arrange it the way that you want it to. It's really great for ergonomics. So this changes through the day. It pulls in what I've got to do, has my email available and shows me like what needs attention. And because it's got all that history, it knows my highest leverage activities and can make educated suggestions as to like what comes next, which I put into a drop down called needs you. And these are the things that actually move the needle, that actually need my attention based on the history sitting in these properties.

**6:46** · What sets this apart from what I see a lot of other people doing is this isn't just a dashboard that shows you stuff. You can actually take action through here as well because we've got all the same connections that I was talking about before. So needs you will say something like maybe I need to draft an email.

### How to research YouTube comments with AI agents

**6:59** · I've got Gmail tied in so I can actually draft and send that through this one dashboard or whatever action I need to take as long as I've connected that on the back end. All of my different workflows I can do through here. I can create shorts through here. I can do my content research through here. You can fatten this out to do anything your AI agents were doing for you already. For example, my content tab, I can grab like five or 10 different videos and see what people are talking about and then just like sick my AI agents on that topic.

### The 3 things that make an Obsidian backend work

**7:23** · It'll scrape the comments and just get a feel for what people are saying and then I can narrow in on the topics that like suit me. It can make suggestions about what works for me too, but it's not just making it up because it's got historical data about what works on my channel. If this all looks complicated, it's really not. It's just a lot of small things kind of stacked on top of each other, but the thousand foot overview is markdown files with front matter properties, making sure to have an agents file at the top of every folder, and then making sure that you have some way of keeping track of findings, and you can improve your agents over time.

### How to get this Obsidian app

**7:53** · From there, there's really nothing you can't build on top of this. And a lot of folks are very, very close using Obsidian as like a visualizer second brain, but if you take a step back and just picture it as a back end, it opens up so many more possibilities for you.

**8:04** · If you want to learn to build like this for yourself, I've put together a lot of resources in my school community where you can go in and learn how to build your own Obsidian plugins. Also, I've put together the exact app that I was showing you in this video. It's available through the VIP membership. If you want to check it out first, there's a clickable demo. I'll leave a link to that in the description as well. Thank you so much for hanging out with me.

**8:22** · Make sure to check out this video, and I'll see you in the next one.