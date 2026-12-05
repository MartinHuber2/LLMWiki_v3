---
title: "I Built a Second Brain That Organises Itself (and you can too!)"
source: "https://www.youtube.com/watch?v=g8hmAjogElQ&list=PLh7JnnxvgaumZLPmxQJvzTO351VwGV9P-&index=36"
author:
  - "[[Paul O'Malley]]"
published: 2026-01-25
created: 2026-12-05
description: "Does your productivity system always fall apart after two weeks?If you know the cycle of getting motivated, building a perfect dashboard, and then abandoning it because the admin work becomes too mu"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=g8hmAjogElQ)

Does your productivity system always fall apart after two weeks?  
  
If you know the cycle of getting motivated, building a perfect dashboard, and then abandoning it because the admin work becomes too much—this video is for you.  
  
In this guide, I walk you through how to build an AI-powered Obsidian Vault that bridges the gap in your executive function. By combining the flexibility of Markdown with the power of Google Gemini, we create a "Second Brain" that actually does the heavy lifting for you.  
  
We aren't just building a note-taking app; we are building an engine that automatically files your notes, plans your day, and summarises your thoughts.  
  
📂 IN THIS VIDEO, YOU WILL LEARN:  
✅ The "Chassis & Engine" Setup: How to install Obsidian and the Gemini Scribe plugin to give your notes superpowers.  
✅ The Setup Wizard: How to use prompt engineering to turn Gemini into a specialised system administrator that interviews you to build a custom folder structure.  
✅ PARA Method Automation: Implementing a system that distinguishes between active Projects and maintaining Areas without the manual burnout.  
✅ Daily Workflows: My personal routine for Morning Plans, "De-roboticising" text, and the automated Daily Review that clears your mental RAM.  
✅ Privacy & Security: How to handle API keys safely and ensure you own your data forever.  
  
🔗 LINKS MENTIONED:  
🔗 Download the English Template Files: https://drive.google.com/uc?export=download&id=1DwOPHXXMQ\_FaJyeI8831DhaXOJ\_oz61i  
🔗 Download the Italian Template Files: https://drive.google.com/uc?export=download&id=1FRFrWXWvRmv43W5gnQzSapR2XYOZ8vxp  
🔗 Download the Spanish Template Files: https://drive.google.com/uc?export=download&id=15Vxkr-bAmFQWktde\_0BMePFXXs0AQsGG  
🔗 Get Your Google API Key: https://aistudio.google.com/  
🔗 Markdown Guide: https://www.markdownguide.org/  
  
💡 KEY TIMESTAMPS:  
00:00 - The problem with most productivity systems  
01:55 - Why Obsidian & Markdown?  
03:23 - Step 1: Installing the "Chassis" (Template)  
05:00 - Step 2: Installing the "Engine" (Gemini Scribe)  
07:12 - Step 3: Adding the "Fuel" (API Key Security)  
13:47 - The Setup Wizard: Teaching AI to drive  
19:44 - The Workflow: Capture Now, Organize Later  
23:26 - My Daily Routine (Morning Plan & Evening Review)  
  
#ObsidianMD #GoogleGemini #SecondBrain #Productivity #AI #NoteTaking #PARA #ADHD #GeminiScribe #PersonalKnowledgeManagement #Automation #Markdown #Tech #Workflow #ObsidianSetup  
  
Music from #Uppbeat  
https://uppbeat.io/t/haquin/midnight-cereal  
https://uppbeat.io/t/needmospace/golden-hour  
https://uppbeat.io/t/needmospace/opus-focus  
https://uppbeat.io/t/needmospace/afternoon-nap

## Transcript

### The problem with most productivity systems

**0:02** · Welcome to this walkthrough guide on how to build an AI-powered Obsidian Vault.

**0:12** · If you are anything like me, you know this cycle.

**0:16** · You watch a great productivity video on YouTube, you get super motivated, and then you move your entire life into a brand new note-taking app.

**0:25** · You spend about 3 days building out the perfect dashboard in Notion or a brand new colour coded system in OneNote.

**0:32** · And it works great... for about 2 weeks or so.

**0:37** · But then the novelty starts to wear off. Life gets busy. You stop tagging your notes. You stop filing things in the right folders.

**0:47** · Basically the friction of maintaining the system just simply becomes too much work – especially if, like me, you have an ADHD brain that hates doing admin work.

**0:58** · And so the system sits there and it starts to rot.

**1:02** · And eventually, you basically just declare mental bankruptcy.

**1:06** · You abandon the ship, leaving behind a digital graveyard of unfinished ideas, looking for the next shiny new app, hoping that this one is finally going to be the one that works.

**1:17** · I know this pattern because I was stuck in that loop for years.

**1:22** · Until eventually I realised I didn't need a better a pp.

**1:26** · What I needed was a better system that bridges the gap in my own executive function.

**1:32** · I needed essentially a second brain that does the heavy lifting for me.

**1:38** · So I built an environment that works for me.

**1:41** · I've been using it successfully for a while now and a few of my colleagues have even adopted it too.

**1:47** · So I hear what you might be asking. Why Obsidian? Why not just use Notion or Evernote or OneNote?

### Why Obsidian & Markdown?

**1:55** · Well honestly, the answer is surprisingly simple. And it's Markdown.

**2:01** · Now, if you haven't used it before, Markdown is essentially the universal standard for formatting plain text.

**2:08** · Instead of clicking a bold button, which you can still do, but you could just put two asterisks around a word.

**2:15** · Instead of a complex proprietary file format that locks you in, your notes are saved as simple text files.

**2:23** · This makes them universally compatible, future proof and incredibly lightweight.

**2:29** · Think about it. Some Microsoft Word documents from the 90s can be surprisingly hard to open today.

**2:36** · But a plain text file from 50 years ago is still readable.

**2:41** · That is the level of longevity that we want for our second brain.

**2:46** · I've dropped the link in the description if you want to geek out on exactly how Markdown works.

**2:51** · But the key takeaway is this: Because it is a universal standard, you own your data forever.

**2:58** · And more importantly for this particular setup, it's also the native language of AI.

**3:04** · Whether you use Gemini, Claude or ChatGPT, they all speak Markdown language perfectly.

**3:12** · This allows us to build a seamless bridge between your messy thoughts and the AI's structured processing.

**3:19** · So with all of that out of the way, let's get this whole thing built.

### Step 1: Installing the "Chassis" (Template)

**3:25** · Step 1 is to grab the zip file from the link in the description.

**3:29** · Once it's in your downloads, go ahead and unzip it.

**3:33** · You'll see a folder called template files.

**3:37** · Now this isn't just a folder, this is going to be your new brain.

**3:41** · It contains all the folders, templates and settings pre-built for you.

**3:47** · But be sure to pause here, you want to rename this folder to whatever you want your vault to be called.

**3:53** · I'm calling mine Alex Gemini Vault, because today I'm role playing as Alex, a freelance web developer and photographer.

**4:02** · I want to show you that this system isn't just perfect for me, it actually adapts to who you are.

**4:09** · Now we open up Obsidian.

**4:12** · You'll see a big purple button that says create a new vault.

**4:16** · Just ignore that.

**4:18** · Instead you want to click on open folder as a vault.

**4:22** · Navigate to the folder that we just renamed, select it and hit open.

**4:27** · And we're in.

**4:29** · You can think of this as the chassis for our car.

**4:32** · It's the structure that kind of holds everything together.

**4:36** · But right now, it's just a parked car, it's not going anywhere because it doesn't even have an engine.

**4:44** · Inside the start here folder, you'll find a user guide.

**4:48** · If you prefer reading to watching, that file is going to be your best friend.

**4:53** · But for those that prefer to watch and follow along, let's go build the engine.

**4:59** · First we need to pop the hood, so go down to the bottom left corner and click on the gear icon to open your settings.

### Step 2: Installing the "Engine" (Gemini Scribe)

**5:07** · Now head down the list to the tab that says community plugins.

**5:12** · By default, Obsidian starts in what's known as restricted mode to keep things safe.

**5:18** · But we want to give our notes some AI superpowers, so we need to turn this off.

**5:23** · Go ahead and click turn on community plugins.

**5:27** · And with that, the store is now open for business.

**5:31** · Click browse to go and search the directory. There's literally thousands of plugins available.

**5:37** · In the search bar, type Gemini Scribe. This is the specific engine that we're installing in our car today.

**5:45** · Click install. It usually only takes a few seconds to download the files.

**5:50** · And there we go.

**5:52** · Once it's installed, don't forget the most crucial step.

**5:55** · You have to click enable to actually turn the engine on.

**6:00** · Now that it's running, click options to configure it.

**6:05** · First, let's check out the your name section. This is where we tell our agent what to call us.

**6:12** · I will enter in Alex, since I am role playing as Alex today.

**6:16** · Next, look at the plugin state folder just below it. By default, this creates a generic folder that's going to clutter up your main root directory.

**6:26** · So let's hide the machinery. Change this path to Metadata > Gemini Scribe.

**6:33** · Next, turn on session history. This is a game changer.

**6:37** · It essentially gives you a save game feature.

**6:40** · It saves your AI chats as actual files in your vault.

**6:45** · Now this isn't just about being able to resume a chat, which you can.

**6:50** · What it means though is that your own AI interactions become part of your knowledge base.

**6:56** · You can search them, link to them and even ask the AI to reflect on past conversations to find patterns in your own thinking.

**7:04** · That's a seriously powerful feedback loop.

**7:08** · Now we have the chassis and we have the engine, but an engine won't run without fuel.

### Step 3: Adding the "Fuel" (API Key Security)

**7:14** · That fuel is your API key. So open your browser and head to aistudio.google.com.

**7:22** · Look for the button in the bottom left corner that says get API key.

**7:27** · Click on that and then click the option that says create API key.

**7:32** · Now you might need to select a project first. If you don't have one, just click create new project.

**7:38** · It only takes a second.

**7:41** · Once it's created, you'll notice something important.

**7:44** · The API key itself does not show up in the user interface here.

**7:48** · You cannot actually read the text of the key here and that is intentional for security.

**7:54** · You just need to look for the copy button and click that to grab it to your clipboard.

**7:59** · And while we're here, a serious note on security.

**8:03** · You will notice that I'm going to be aggressively blurring my key out in this video.

**8:07** · I cannot stress this enough. Do not share this key with anyone.

**8:13** · This key is essentially like your credit card in text form.

**8:17** · And here's why. While Google offers a generous free tier, this is real cloud computing power.

**8:24** · If someone else gets your key and starts running scripts, they are using your quota and potentially running up your bill.

**8:32** · So if you ever think you accidentally leaked it, be sure to come back to this dashboard and delete it immediately.

**8:38** · You can always create a new one if you need.

**8:42** · Now back in Obsidian, let's paste that key into the API key box.

**8:48** · And finally, let's check out the model options.

**8:51** · If you're on the free tier, I highly recommend selecting a flash or flash lite model to avoid hitting any daily limits.

**8:59** · Save the pro models for when you need heavy reasoning.

**9:03** · Now, a quick side note for the power users and developers watching.

**9:08** · Everything we're doing here with the Gemini Scribe plugin can also be done using Gemini CLI or command line interface.

**9:16** · There's another community plugin that's called Terminal, which can be installed to give you a command line right here inside Obsidian.

**9:25** · The main advantage of using this method is authentication.

**9:29** · So instead of pasting an API key, you can simply just sign in with your Google account.

**9:35** · If you live in the terminal, the CLI is likely a cleaner and slightly more powerful workflow.

**9:41** · And it's also worth noting that while this whole setup is currently built around Gemini, the core principle applies to other language models as well.

**9:49** · Because we are using Markdown, you're not locked in.

**9:53** · If you have a Claude Code or OpenAI Codex subscription, you could simply use a different plugin like Smart Composer to achieve a very similar result.

**10:03** · The key here is leveraging whichever AI tool works best for you and your existing subscriptions should you have any.

**10:11** · But for this video, we're going to be sticking with Gemini Scribe.

**10:17** · Now that the engine is installed, let's tighten the bolts on the chassis.

**10:21** · Look at the left sidebar menu in your settings.

**10:24** · You'll see a section for core plugins.

**10:26** · Go ahead and click on Daily Notes.

**10:30** · First up is the date format. I strictly use year, month, day.

**10:35** · There is a very specific reason for this.

**10:37** · Computers sort files alphabetically.

**10:40** · By using this ISO format, alphabetical order becomes exactly the same as chronological order.

**10:47** · Your notes will always line up perfectly from oldest to newest without you ever having to organize them manually.

**10:55** · Next, take a look at the new file location.

**10:58** · Change this to Inbox > Daily Notes.

**11:01** · We want them all in one bucket.

**11:05** · And then the template file location.

**11:08** · Browse and select Metadata > Templates > Daily Note.

**11:12** · This step is pretty critical.

**11:14** · The AI commands that we're going to be using later on, like the morning plan, are programmed to look for specific headers in this file.

**11:22** · If you don't use this template, the AI won't know where to write and the commands basically won't work.

**11:30** · Now one last stop while we're here. Click on Files and Links in the sidebar.

**11:34** · Look for the default location for new notes.

**11:37** · Change this to In the folder specified below and select Inbox.

**11:43** · This supports that whole philosophy of Capture Now, Organize Later.

**11:49** · And then finally, look for Default Location for new attachments.

**11:53** · Change this also to In the folder specified below, but then set the path to Attachments.

**12:00** · This forces all of your images into their own dedicated closet, keeping your actual notes nice and clean.

**12:08** · Now, before we wake up the AI, a quick word on freedom and synchronization.

**12:14** · Because Obsidian stores these files right on your computer, you own your data.

**12:20** · But that also means that it doesn't magically appear on your phone unless you tell it to.

**12:26** · You have two main options here and honestly you're free to choose either.

**12:31** · Option 1 is Obsidian Sync. This is the official paid service.

**12:35** · It's the easiest way to sync between iPhone, Android, Mac and Windows.

**12:41** · Basically, it just works.

**12:43** · Option 2 on the other hand is the potentially free route.

**12:47** · Because these are just text files, you can just move this entire Vault folder into your Google Drive or iCloud Drive.

**12:56** · But one word of warning here. Do not use both at the same time.

**13:01** · Please don't put your Vault in iCloud and turn on Obsidian Sync.

**13:05** · That is just a recipe for data corruption.

**13:08** · Essentially, pick a lane and stick to it.

**13:12** · Now here is also the ultimate proof that you aren't locked in.

**13:16** · Go to any note, right click on the title and select 'Reveal in System Explorer' or finder if you're on a Mac like I am.

**13:24** · This opens the actual folder on your hard drive.

**13:28** · There is your file. You can open it in VS Code, Notepad, email it or move it to a different app entirely.

**13:36** · You are never trapped in this system.

**13:40** · Ok, now the car is built, the engine is installed and it's fueled up.

**13:44** · Now we basically need to teach it how to drive.

### The Setup Wizard: Teaching AI to drive

**13:48** · So navigate back to the Start Here folder and open the file named 'Setup Wizard'.

**13:54** · Now please note, we're not actually going to edit this file ourselves.

**13:58** · You can think of this document as the driver's manual.

**14:01** · It contains the prompt engineering that converts Gemini from a generic chatbot into a specialised system administrator.

**14:09** · To run it, take a look at the ribbon menu on the far left hand side.

**14:13** · You will see a small sparkle icon. Click that.

**14:18** · Now we need to tell the AI what to read.

**14:20** · So we simply type the @ symbol.

**14:23** · In this system, the @ symbol essentially acts like an attachment selector.

**14:28** · So choose the setup wizard file from the list.

**14:32** · This loads those instructions into the AI's memory.

**14:35** · And then simply type 'I am ready to start the interview' and hit enter.

**14:41** · The AI is now processing.

**14:43** · It's adopting the persona of a consultant and preparing to interview us.

**14:49** · Here is question 1. It asks about my profession.

**14:52** · I'm going to answer as Alex, our web developer.

**14:56** · Now why is this important?

**14:58** · The system needs to know your work context to structure your project's folder.

**15:03** · If I tell it I'm a developer, it will probably create folders for code bases.

**15:07** · If I told it I was a chef, it would probably create folders for menu planning instead.

**15:12** · It tailors the taxonomy to you.

**15:17** · Question 2. It asks about hobbies.

**15:20** · I'll mention landscape photography.

**15:22** · The logic here is crucial.

**15:25** · The system here is using the PARA method.

**15:28** · It needs to know the difference between a project, which has a deadline, and an area, which is a standard to be maintained.

**15:35** · This prevents project burnout by ensuring that your hobbies aren't treated like urgent tasks.

**15:41** · If you ignore a project, it fails.

**15:44** · If you ignore an area, it just degrades slowly.

**15:48** · The AI understands this distinction.

**15:52** · Question 3. The migration check.

**15:55** · It asks if you have any existing notes to import.

**15:59** · If you're an existing Obsidian user, this is your moment.

**16:03** · You can now drag and drop your entire old Obsidian vault into the inbox folder right now.

**16:09** · The AI would then scan every single file and propose a plan to file them into your new structure.

**16:16** · But for today, I'm just going to say no and start fresh.

**16:21** · Question 4. Daily notes.

**16:24** · I tell it that I'd like them to archive them monthly.

**16:28** · This setting tells the AI to act as a janitor, automatically sweeping my old daily notes into archive folders so that my workspace stays pristine.

**16:39** · And then finally, tone and dialect.

**16:42** · I'm specifying Australian English.

**16:44** · This is the secret sauce for the de-aiify command.

**16:48** · It ensures that the output sounds human and local, not like a generic robot.

**16:55** · Ah, now stop and look at this popup.

**16:58** · The AI is asking for permission to create folders.

**17:02** · Tick this box that says "Don't ask again for this session" and click allow.

**17:08** · This is what we call a session trust token.

**17:11** · It basically grants permission only until you close the app or start a new chat.

**17:17** · It's the perfect balance between convenience and security.

**17:21** · If you wish to have more control over your systems, you can choose allow or decline on each individual request from the AI.

**17:32** · And then finally, we have the memory commit.

**17:35** · You'll notice that the AI has created a file called agents updated.

**17:40** · You can think of this agent file as essentially the brains of the outfit.

**17:45** · By forcing the AI to write changes to a staging file first though, and asking you to copy and paste them into the main agent's file, we still keep a human in the loop.

**17:56** · You want to think of the AI here as a junior employee.

**18:00** · They can draft the contract, but you are the boss.

**18:03** · You have to sign it before it becomes official.

**18:06** · You are always in control of the files that run your life.

**18:11** · Now, let's take a look at what it built.

**18:14** · It used the PARA method.

**18:16** · Projects, areas, resources and archive.

**18:20** · You can see here inside projects and areas, it has automatically created a collection of folders based on the suggestions it made during the interview.

**18:30** · Now, I personally use the PARA method because it organizes information by actionability.

**18:36** · Is this a project with a deadline or is it just a resource for reference?

**18:41** · That distinction helps keep my brain clear.

**18:45** · Projects are essentially your workbench.

**18:48** · This is where the bulk of your time will likely be spent.

**18:52** · Resources are your library.

**18:54** · You go there to look things up, but you don't live there.

**18:58** · And the archive is essentially your cold storage.

**19:01** · It keeps the system fast by hiding everything that you aren't working on right now.

**19:07** · But you might hate folders.

**19:10** · You might prefer the Zettelkasten method of linking or the Johnny Decimal system.

**19:15** · That is completely fine.

**19:17** · Because this is AI driven, you can literally just start a chat and say, "Hey, I prefer the Zettelkasten method. Please propose a new folder structure and help me move my files."

**19:28** · The AI will then help you refactor the entire vault.

**19:33** · The structure of your notes should always serve you, not the other way around.

**19:41** · Alright, let's now see the magic in action.

### The Workflow: Capture Now, Organize Later

**19:44** · I've just found a great cheat sheet for CSS.

**19:47** · I don't have time to file it.

**19:50** · So instead, I just simply create a new note, paste it in, name it CSS and be done with it.

**19:56** · Capture now, organize later.

**19:59** · And a pro tip, when you want to find that note later, don't go digging through all the folders.

**20:05** · Simply hit Cmd+O (or Ctrl+O on Windows).

**20:09** · This brings up the fuzzy finder.

**20:11** · I just type in CSS and hit enter and I'm there instantly.

**20:16** · Now, let's tidy up.

**20:18** · I open up the chat and ask it to run the inbox processor.

**20:22** · Watch what happens.

**20:23** · The AI reads the content, figures out it's about CSS Grid, gives it a proper title, applies the relevant tags and physically moves it to the right folder.

**20:33** · If I'm ever curious where the AI put it, I can just right click the file tab and choose Reveal in Navigation.

**20:40** · It jumps straight to the folder location in the left hand sidebar.

**20:45** · Now, fast forward to 5pm.

**20:47** · We run our daily review command.

**20:50** · This command runs in 3 distinct phases.

**20:53** · Phase 1 is the input.

**20:55** · The AI asks for final thoughts.

**20:57** · I give it a brain dump, meetings, unfinished tasks, random ideas.

**21:03** · Phase 2 is the triage.

**21:06** · While it processes my notes, it scans the inbox.

**21:09** · If I left anything messy in there today, it would tag it and file it for me automatically.

**21:15** · And Phase 3 is the migration.

**21:18** · This is the magic.

**21:19** · It generates a natural language summary for my day.

**21:23** · And if there's any tasks that I didn't complete, it'll likely create tomorrow's daily note for me now and copy the tasks there.

**21:32** · It helps me close the loop.

**21:35** · I can basically close my computer knowing exactly what I need to do when I wake up, without carrying that mental load with me all evening.

**21:45** · Now, so far we've looked at the standard commands.

**21:49** · But the real power is that you aren't locked into my workflow.

**21:53** · You can build your own tools using this foundation.

**21:58** · To make this easy, I've included a special agent command called, funnily enough, Create Command.

**22:05** · Think of this as a software developer that lives inside your chat window.

**22:10** · Let's say you're a content creator.

**22:12** · You might find yourself constantly rewriting your technical notes into social media posts.

**22:18** · You could build a command called, Content Repurposer.

**22:22** · You would simply tell the agent, I want a command that takes my technical notes and rewrites them for LinkedIn and Threads.

**22:29** · The AI will then interview you and then design the tool for you.

**22:34** · Once it generates the code, it follows the same safety protocols as before.

**22:39** · It creates a new agents updated file.

**22:43** · You simply copy that new recipe, paste it into your main agents file and suddenly you have a brand new tool in your arsenal.

**22:51** · The only limit is your imagination.

**22:56** · And then as a final step of cleanup, if the automation process hasn't automatically removed the Start Here folder for you, you can simply delete that folder as well as the original Gemini Scribe folder that was created by the plugin originally.

**23:12** · And with that, you're basically done.

**23:17** · Now, I've shown you the mechanics. The chassis, the engine, the fuel.

**23:23** · But how does this actually look in practice?

### My Daily Routine (Morning Plan & Evening Review)

**23:26** · Let me walk you through my personal daily routine to show you how I use this system to help me run my life.

**23:34** · In the morning, I start every single day by running the morning plan command.

**23:39** · I grab my coffee, I open up a new chat and I just do a complete brain dump.

**23:44** · I usually do this via voice to text because it's far easier for me to just throw my ideas at a wall via voice.

**23:53** · The AI then takes all of that chaos, figures it all out and structures it into a clear agenda.

**24:01** · And crucially, it automatically links to any of my existing notes for my active projects.

**24:07** · It basically sets the stage for me to help me continue my work throughout the day.

**24:13** · And then as I'm jumping between calls or deep work, I just dump things in the inbox. I don't stop to file any of it.

**24:22** · And if I need to send a quick update or rewrite a drafted note so that it doesn't sound so robotic, I'll use ad-hoc commands like the de-aiify command.

**24:32** · This one is one that honestly I use pretty constantly.

**24:35** · It takes generic robotic text and rewrites it to sound human using my specific tone and my dialect.

**24:43** · It's great for when you know what you want to say, but you can't really get the words out right.

**24:49** · And then in the evening, this is the non-negotiable. I run the daily review.

**24:54** · I decompress. I throw all my final thoughts into the chat and let the AI summarise my wins.

**25:00** · It checks off any tasks that I've completed based on the notes that I gave it, and it moves any unfinished tasks to tomorrow.

**25:08** · It clears my mental RAM so that I can switch off without worrying that I've forgotten something.

**25:14** · And that's honestly just the tip of the iceberg for my workflow.

**25:19** · The beauty of this system is that yours is most likely going to be different.

**25:23** · But you can use this system and make it bend to fit you, instead of you having to try and fit the structure of my tool.

**25:33** · And there you have it. A second brain that actually thinks with you.

**25:38** · We built the chassis, we installed the engine and we filled it with fuel. Now it's ready for you to drive.

**25:44** · The link to the template, as I mentioned, is in the description. Download it, run the wizard and make it your own.

**25:52** · And one last thing, I want to know how you use this.

**25:56** · Did you stick with the PARA structure? Or did you build some crazy custom command? I want to know about it.

**26:02** · Let me know in the comments below. I do read all of them and I'm always looking for ways to improve these systems.

**26:08** · Happy note taking, and I'll catch you in my next video.

**26:14** · Thanks for watching. If you'd like to see more content like this, be sure to check out the channel.

**26:20** · And if you like what you see, don't forget to hit that subscribe button.