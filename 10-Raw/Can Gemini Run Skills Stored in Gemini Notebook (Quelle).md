---
title: "Can Gemini Run Skills Stored in Gemini Notebook?"
source: "https://www.youtube.com/watch?v=ZYu1Vfqk7lo&list=PLh7JnnxvgaumZLPmxQJvzTO351VwGV9P-&index=29"
author:
  - "[[Thoughts Brewing]]"
  - "[[LLC]]"
published: 2026-11-30
created: 2026-12-05
description: "Hit the 100-skill limit in the Gemini app or just have a bunch of unorganized list of skills with no folders? You can use Gemini Notebook as a searchable, categorized skill repository that works right"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=ZYu1Vfqk7lo)

Hit the 100-skill limit in the Gemini app or just have a bunch of unorganized list of skills with no folders? You can use Gemini Notebook as a searchable, categorized skill repository that works right inside your Gemini chats.  
  
I test storing Skill files inside Gemini Notebook (notebook.google.com), organizing them into custom categories, chaining secondary instruction files, and triggering them in the Gemini app using \`@\` mentions.  
  
What you’ll see:  
• How to reformat standard \`SKILL.md\` folder structures into \`Skill: \[Name\].md\` files for Gemini Notebook  
• Calling on the notebook skills from the Gemini sidebar and via \`@ Gemini Notebook\` in any regular chat  
• Calling secondary \`.txt\` instruction files from inside a Markdown skill  
• Categorizing skills into clean groups (Marketing, Sales, Operations) inside your notebook  
• Why native Gemini Notebook "Notes" fail to trigger as skills and why you must upload \`.md\` or \`.txt\` files instead  
  
One catch: If your team requires strict \`folder/SKILL.md\` directory structures, this workaround won't fit that policy. Otherwise, you get 50 sources per notebook on the Free plan (or 300 on Pro) across as many notebooks as you want and Gemini automatically scans across all of them.  
  
I also tried storing the same kind of instructions in notebook notes. Gemini couldn’t find those when I called them by name. If you’re trying this setup, start with an uploaded file and a simple instruction you can check.  
  
✨ Gemini Notebook Weekend Masterclass: https://maven.com/thoughts-brewing-llc/ai-gemini-notebook-weekend-masterclass  
  
🌟 REQUEST A VIDEO → https://thoughtsbrewing.com/en-us/youtube-video-request-page?utm\_source=youtube  
  
❓ ASK A QUESTION → https://thoughtsbrewing.com/en-us/ask-us-anything-business-tech?utm\_source=youtube  
  
#GeminiNotebook #NotebookLM #AISkills #AIQuickTips #ThoughtsBrewing  
  
▶️ Watch Next  
→ Can you create Skills in Gemini Notebook?: https://youtu.be/t07ZDHCUrc8?si=Pe4Znuc1G0D\_GsSo  
  
→ How to Use Skill Builder in Google Docs: https://youtu.be/jd48Ns9RkL8?si=n0sc11UADg7GumqW  
  
→ Gemini Skills: https://youtu.be/oiFC51BOLcw?si=5d4hQA3AwI7AF44O  
  
→ Add Files to AI Skills in Gemini: https://youtu.be/KRN3Zv4CUxw?si=sQecXl4LDYJ4FrWJ  
  
➡️ BLOG: https://thoughtsbrewing.com/en-us/blog-subscription?utm\_source=youtube  
  
➡️ SUBSCRIBE: https://www.youtube.com/@thoughtsbrewingllc  
  
Timestamps  
00:00 - Why use Gemini Notebook as a Skill library?  
01:05 - Adapt the SKILL.md format for Gemini Notebook Sources  
03:29 - Call a Skill stored in Gemini Notebook from the Gemini app  
04:50 - Test a Skill in Gemini Notebook that references another file  
06:15 - Connect Gemini Notebook from a regular chat  
07:05 - Organize Skills into categories in Gemini Notebook  
08:11 - Test a Skill stored as a notebook note (Does Not Work)  
09:24 - When a notebook skill library makes sense  
  
Keywords  
Gemini Notebook Skill Library, Can Gemini Run Skills From Gemini Notebook, How To Store Gemini Skills In NotebookLM, Gemini Skills Markdown Files, AI Skills, SKILL.md, Gemini Notebook Skills Files Vs Notes, How To Call Notebook Skills In Gemini, How To Organize Gemini Skills By Category, Gemini Skill Instructions In A Separate File, Gemini Notebook Skill Repository, Bypass Gemini 100 Skill Limit, How To Organize Gemini Skills, Store Gemini Skills In Gemini Notebook, Gemini Notebook Connected App Skills, Custom Skills In Gemini App, NotebookLM Skills Repository, Categorize Gemini Skills, Upload Markdown Skills Gemini Notebook, Gemini @ Gemini Notebook Skills, Manage More Than 100 Gemini Skills, Google AI, Google Gemini, Gemini AI Skills, AI Skills in Gemini Notebook

## Transcript

### Why use Gemini Notebook as a Skill library?

**0:04** · \<b>I wanted to see if I could use Gemini\</b> \<b>Notebook as a skill\</b> \<b>repository for Gemini app.\</b> \<b>Why might you want to do this?\</b> \<b>The Gemini app has a currently at least\</b> \<b>The Gemini app has a currently at least\</b> \<b>Gemini app has a\</b> \<b>skill limit of 100 skills.\</b> \<b>Today it's the end of November of 2026.\</b> \<b>100 skills might sound like a lot until\</b>

**0:28** · \<b>you start using skills\</b> \<b>in Gemini app and you'll\</b> \<b>realize how quickly you'll fill those up\</b> \<b>and want to have more.\</b> \<b>So until they increase the number of\</b> \<b>skills you can have a Gemini app,\</b> \<b>I wanted to look for other solutions and\</b> \<b>Gemini Notebook just\</b> \<b>seemed like an obvious choice.\</b> \<b>seemed like an obvious choice.\</b> \<b>So let me show you what I came up with.\</b> \<b>Now this is the web interface for\</b> \<b>Gemini Notebook and\</b> \<b>that is notebook.google.com\</b>

**0:54** · \<b>and if you're doing this along with me\</b> \<b>you'll have to log in\</b> \<b>with a Google account.\</b> \<b>If you need to create a new\</b> \<b>notebook you do that here.\</b> \<b>I will go into the\</b> \<b>notebook that I created for this.\</b> \<b>So a couple of things to\</b> \<b>note from the beginning.\</b> \<b>Because of the way that Gemini Notebook\</b>

### Adapt the SKILL.md format for Gemini Notebook Sources

**1:11** · \<b>allows you to store your\</b> \<b>sources, I had to change\</b> \<b>some things with the\</b> \<b>normal convention for skills.\</b> \<b>So I'm going to switch over to a\</b> \<b>whiteboard and go through some of this.\</b> \<b>So the way this would normally work is if\</b> \<b>you had a skill named\</b> \<b>Marketing Skill 1, you\</b> \<b>would create a folder\</b> \<b>named Marketing Skill 1.\</b> \<b>And within that folder you would create a\</b> \<b>file called SKILL.md.\</b> \<b>And then within the SKILL.md file you\</b>

**1:39** · \<b>would have your three dashes here.\</b> \<b>This is just your front matter.\</b> \<b>And you would have a name which would\</b> \<b>match the folder name.\</b> \<b>And then you would have a description\</b> \<b>which would basically\</b> \<b>say how and when the skill\</b> \<b>will be used.\</b> \<b>And then under your front matter you're\</b> \<b>just going to have your instructions.\</b> \<b>I just have a simple, this is kind of\</b> \<b>like a hello world,\</b> \<b>just basically testing that\</b> \<b>this skill will work.\</b> \<b>This would be how\</b> \<b>you'd normally set it up.\</b> \<b>But again, Gemini\</b> \<b>But again, Gemini\</b> \<b>Notebook, I can't have a folder.\</b> \<b>And the other problem is I can't name\</b>

**2:13** · \<b>every skill SKILL.md\</b> \<b>because then I can't differentiate\</b> \<b>them.\</b> \<b>So instead of using this convention to,\</b> \<b>to adapt it for\</b> \<b>Gemini Notebook, I had to\</b> \<b>make some changes.\</b> \<b>Instead of having a folder, I\</b> \<b>basically just have each\</b> \<b>basically just have each\</b> \<b>source and I just did skill\</b> \<b>colon and then the name of the skill.\</b> \<b>So this is the same Marketing Skill 1,\</b>

**2:35** · \<b>but this is the format I used.\</b> \<b>And then this is the front matter, same\</b> \<b>idea, name and description,\</b> \<b>and then the instructions.\</b> \<b>Again, for most of these I just have to\</b> \<b>Again, for most of these I just have to\</b> \<b>print skill name and\</b> \<b>print skill name and\</b> \<b>then success just because I\</b> \<b>just wanted a really basic test.\</b> \<b>So now let me switch back over.\</b> \<b>Now that's the format for most of these\</b> \<b>and I have a couple of\</b> \<b>and I have a couple of\</b> \<b>different categories of\</b> \<b>skills.\</b> \<b>So I have Marketing Skill 1, Marketing\</b> \<b>Skill 2, Marketing Skill\</b> \<b>3, then I have Sales Skill\</b> \<b>3, then I have Sales Skill\</b> \<b>1, Sales Skill 2, Sales Skill 3.\</b>

**3:06** · \<b>And then the Ops one is a little\</b> \<b>different, so I'll show you that last.\</b> \<b>I'm not sure why, but in Gemini Notebook\</b> \<b>if I click on one of\</b> \<b>these, it doesn't show\</b> \<b>up correctly.\</b> \<b>up correctly.\</b> \<b>This is the way that I actually uploaded\</b> \<b>the file, but for some\</b> \<b>reason it actually renders\</b> \<b>in here like this.\</b> \<b>So I don't know why, but this is not how\</b> \<b>the file actually looks.\</b> \<b>Moving on and switching over to Gemini\</b> \<b>now, if I just, there\</b> \<b>now, if I just, there\</b> \<b>are multiple ways that I\</b> \<b>can connect and do this.\</b> \<b>So the easiest way is if I just go into\</b>

### Call a Skill stored in Gemini Notebook from the Gemini app

**3:39** · \<b>notebooks on the left hand\</b> \<b>side and I select a notebook\</b> \<b>side and I select a notebook\</b> \<b>and then I call the skill.\</b> \<b>So I'll just do @ and then.\</b> \<b>So if I just call the skill like that and\</b> \<b>I don't even put skill colon, I just call\</b> \<b>at marketing skill 1.\</b> \<b>It works.\</b> \<b>And then it even\</b> \<b>references the skill here.\</b> \<b>Now if I do the same\</b> \<b>thing for marketing skill 2.\</b>

**4:07** · \<b>It also works.\</b> \<b>So now looking at what else I have in\</b> \<b>here, let's just do sales skill.\</b> \<b>So this is sales skill 1.\</b> \<b>That one's a little different and I\</b> \<b>probably should have\</b> \<b>shown you this first, but the\</b> \<b>instructions I have for sale skill 1\</b> \<b>here, I have multiple things.\</b> \<b>I print sales skill on success and then I\</b> \<b>have add a motivational sales quote.\</b> \<b>So that did actually work.\</b> \<b>Okay, so what this tells me is that I can\</b>

**4:39** · \<b>add multiple skills in Gemini notebook.\</b> \<b>And as long as I'm\</b> \<b>consistent with the name.\</b> \<b>And then I call them in line with how I\</b> \<b>And then I call them in line with how I\</b> \<b>would normally call them.\</b> \<b>It seems to work.\</b> \<b>So then I change things a\</b> \<b>little bit with the ops skill.\</b>

### Test a Skill in Gemini Notebook that references another file

**4:55** · \<b>Again, disregard the way the front matter\</b> \<b>shows up in here, but\</b> \<b>I added the same start.\</b> \<b>I added the same start.\</b> \<b>So print ops skill 1 success.\</b> \<b>And then I wanted to see if I could have\</b> \<b>it call a different file.\</b> \<b>So now this has follow the instructions\</b> \<b>in Ops\_test.txt.\</b> \<b>in Ops\_test.txt.\</b> \<b>And that is a different file that I saved\</b> \<b>in here, which is right here.\</b> \<b>And all this has is two lines.\</b> \<b>Two lines of instructions.\</b> \<b>First one is to print the alphabet\</b> \<b>backwards and just have a little starter\</b>

**5:26** · \<b>here and start with the Z dot dot dot and\</b> \<b>then print success again.\</b> \<b>So ops skill has again ops skill one\</b> \<b>So ops skill has again ops skill one\</b> \<b>print ops skill one success and then it's\</b> \<b>going to do the alphabet backwards and\</b> \<b>then say success again.\</b> \<b>then say success again.\</b> \<b>So now if I call that.\</b> \<b>And also works ops skill one success.\</b> \<b>And also works ops skill one success.\</b> \<b>Alphabet backwards success again.\</b> \<b>So I mean multiple things worked here.\</b> \<b>I called a different skill. That's the\</b> \<b>third time that works.

**5:56** · So\</b> \<b>that's not news anymore.\</b> \<b>that's not news anymore.\</b> \<b>It read the instructions in this skill,\</b> \<b>which again third time not news.\</b> \<b>And then it also\</b> \<b>connected to a separate file.\</b> \<b>Remember these two\</b> \<b>instructions were in a separate file.\</b> \<b>Read instruction one read\</b> \<b>instruction two.

**6:12** · All of it worked.\</b> \<b>So now the other thing you can do from\</b> \<b>Gemini is you can call instead of coming\</b> \<b>to the notebook on the side.\</b> \<b>You can actually just go to a regular\</b> \<b>chat and then just do @Gemini notebook.\</b> \<b>You can either type it or select it.\</b> \<b>Select it.\</b> \<b>And then once you have it in here, you\</b> \<b>can still call the skills the same way.\</b> \<b>So I'll just do ops.\</b> \<b>skill one.\</b> \<b>This has the extra stuff to connect\</b> \<b>because that's what I asked it to do.\</b>

### Connect Gemini Notebook from a regular chat

**6:46** · \<b>And then again connected to this.\</b> \<b>Read the skill.\</b> \<b>First step was to say ops skill one success.\</b> \<b>Second step alphabet\</b> \<b>backwards third step success again.\</b> \<b>Now I realize these aren't this isn't a\</b> \<b>skill you're going to actually do.\</b> \<b>This is really just more\</b> \<b>a test of functionality.\</b>

**7:03** · \<b>But again, this also worked.\</b> \<b>Now switching back over.\</b> \<b>My takeaways from this.\</b> \<b>I mean, I'm not going to\</b> \<b>go through the rest of them.\</b> \<b>I will tell you that I've\</b> \<b>tried all of these separately.\</b> \<b>All of them worked.\</b> \<b>And the whole idea here\</b> \<b>was to have multiple skills.\</b> \<b>And then one of the things that you can\</b> \<b>do within Gemini notebook\</b> \<b>that you cannot do in Gemini,\</b> \<b>at least currently, is you can click on\</b> \<b>at least currently, is you can click on\</b>

### Organize Skills into categories in Gemini Notebook

**7:30** · \<b>the little icon on the upper left here\</b> \<b>and you can actually categorize things.\</b> \<b>So again, within Gemini app, you can only\</b> \<b>do 100 skills and there's no way to\</b> \<b>actually categorize them except for like\</b> \<b>installed and not installed,\</b> \<b>which I don't really find that useful.\</b> \<b>I named these marketing skills 123\</b> \<b>and sales skills 123 so that I could show\</b>

**7:52** · \<b>you how to categorize them.\</b> \<b>But now if I do this now all my marketing\</b> \<b>skills are right here.\</b> \<b>All my sales skills are right here, etc.\</b> \<b>And then even if it didn't auto put them\</b> \<b>in the right place, I can\</b> \<b>move them to wherever I want.\</b> \<b>In addition to being able to store more\</b> \<b>skills in here, I can\</b> \<b>also categorize them.\</b> \<b>Now, one thing I will note in here is I\</b> \<b>have this section up here with PM skills.\</b> \<b>And this is the same setup.\</b> \<b>This is if I chose a note source up here\</b>

### Test a Skill stored as a notebook note (Does Not Work)

**8:24** · \<b>and this is the same front\</b> \<b>matter and then instruction.\</b> \<b>The reason I have this in here is to show\</b> \<b>you that this does not work.\</b> \<b>If you do it as a note, it doesn't\</b> \<b>actually call it from Gemini.\</b> \<b>I can show you that\</b> \<b>this is just PM skill one.\</b> \<b>So if I come in here and I do the same\</b> \<b>same thing that has\</b> \<b>worked in every other one.\</b> \<b>So I just call at PM skill one.\</b>

**8:54** · \<b>It can't find it.\</b> \<b>And it even starts listing\</b> \<b>the skills that it can see.\</b> \<b>And then this is a\</b> \<b>different skill test that I have.\</b> \<b>different skill test that I have.\</b> \<b>So there are other skills in there too.\</b> \<b>But if you put it in as a\</b> \<b>note, it will not see it.\</b> \<b>So just keep that in mind if\</b> \<b>you choose to build this out.\</b> \<b>And I built multiple ones here.\</b> \<b>I tried the other ones again.\</b> \<b>I'm not going to go\</b> \<b>through and show you that.\</b> \<b>It's the same thing.\</b> \<b>None of the notes worked.\</b> \<b>It only worked when I actually uploaded\</b> \<b>markdown files or a text file.\</b>

**9:23** · \<b>So after running a bunch of tests in\</b> \<b>here, my takeaways from this are if you\</b> \<b>are at or near the skill maximum in\</b> \<b>Gemini app, which again, right now,\</b> \<b>it's end of November 2026.\</b> \<b>Right now, their limit is 100 skills.\</b>

### When a notebook skill library makes sense

**9:40** · \<b>If you're at or near that limit and\</b> \<b>If you're at or near that limit and\</b> \<b>you're able to change the formatting a\</b> \<b>little bit of how you have your skills,\</b> \<b>it seems to be a viable option to use\</b> \<b>Gemini notebook for skills.\</b> \<b>Again, if you're if you're a company\</b> \<b>policy or personal policy is that you\</b> \<b>policy or personal policy is that you\</b> \<b>have to have this\</b> \<b>have to have this\</b> \<b>structure, a folder, skill.md, etc.\</b>

**10:02** · \<b>Then this won't really work.\</b> \<b>But if you're able to change the\</b> \<b>formatting slightly and you don't have to\</b> \<b>format it this way,\</b> \<b>this is just what I chose.\</b> \<b>But if you're able to change the\</b> \<b>formatting because this doesn't hold\</b> \<b>folders and because you\</b> \<b>can't name every skill SKILL.md.\</b> \<b>You can put them in Gemini notebook and\</b> \<b>the advantages you have in here and you\</b> \<b>can categorize them,\</b> \<b>which I think is really nice.\</b> \<b>You can categorize the skills and then\</b> \<b>depending on what level plan you have in\</b>

**10:32** · \<b>there, you can add more sources.\</b> \<b>there, you can add more sources.\</b> \<b>So even if you have a free plan, you can\</b> \<b>do 50 sources per notebook.\</b> \<b>So this is just one notebook.\</b> \<b>So if I wanted, I can come back and I\</b> \<b>could add skill vault 2 skill vault\</b> \<b>3 and that that\</b> \<b>would be 50, 50, 50, 50.\</b>

**10:51** · \<b>In this case, I have a pro plan to life\</b> \<b>300 sources per notebook.\</b> \<b>So I can I don't know\</b> \<b>what the upper limit is.\</b> \<b>I also don't know if there is one because\</b> \<b>I can just keep adding new notebooks.\</b> \<b>And if you look in\</b> \<b>Gemini, when I called it.\</b> \<b>This one, I didn't\</b> \<b>even call out a notebook.\</b> \<b>I just connected to Gemini notebook.\</b> \<b>And.\</b> \<b>It will scan all of my\</b> \<b>notebooks and find the skills.\</b> \<b>So I don't even have to\</b> \<b>call out skill vault one here.\</b>

**11:16** · \<b>If I connect to it over here, I chose to\</b> \<b>If I connect to it over here, I chose to\</b> \<b>do that, but I don't have to.\</b> \<b>I can just connect to Gemini\</b> \<b>notebook, do at skill name.\</b> \<b>It will find it in\</b> \<b>whichever notebook you have it in.\</b> \<b>I obviously can't speak for the future.\</b> \<b>Google could change this,\</b> \<b>make it so it doesn't work.\</b> \<b>I don't know why they would.\</b> \<b>But who knows?\</b> \<b>From what I've seen from what I tested,\</b> \<b>this seems like a viable option.\</b> \<b>So if you are at or near your\</b> \<b>skill limit for a Gemini app,\</b> \<b>or if you just actually want to be able\</b>

**11:46** · \<b>to categorize skills\</b> \<b>and do some other things,\</b> \<b>I would look at Gemini notebook.\</b> \<b>If you don't know how to use Gemini\</b> \<b>notebook, we have a ton of videos on it.\</b> \<b>It might be under notebook LM because\</b> \<b>that was the old name of it.\</b> \<b>But we have many, many\</b> \<b>videos on how to use it.\</b> \<b>There are other tweaks\</b> \<b>that you want to make.\</b> \<b>You'll have to just kind of try them out\</b> \<b>and see what works for you.\</b> \<b>But hopefully that was helpful.\</b> \<b>So thank you for watching\</b> \<b>and we'll see you next time.\</b>