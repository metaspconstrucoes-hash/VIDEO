# Video 05 — Step 1: Metadata, Description, Settings & Full Transcript

## Metadata
- **Title:** Master Camera Movements in After Effects 2026
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=QmXThvJSwCY
- **Video ID:** `QmXThvJSwCY`
- **Duration:** 11:45 (`705000 ms` / `704.5 s`)
- **Published:** 2026-07-20T22:30:02Z
- **Views / Likes:** 61,213 / 3,268
- **Chapters:** None listed in YouTube metadata/description.

## Links (Project Files / Assets / Tools)
- 1-1 Mentorship: https://wanscreatorlab.com/
- Store: https://naughtyyjuan.shop/

## Full Description
```
Apply to be my 1-1 student: https://wanscreatorlab.com/

The ULTIMATE Smooth Camera Movement Tutorial in After Effects

I've been making motion graphics and After Effects edits for 7 years. In this video I break down the 2 biggest camera movement mistakes editors make and show you exactly how to fix them using the null stacking method to create buttery smooth camera movements

My Store: https://naughtyyjuan.shop/

#aftereffects #aecameramovement #aetutorial
```

## Extracted Plugins, Presets, Shortcuts, Numbers & Settings
- **Core Technique — Null Stacking (`[00:00:30]`–`[00:01:00]`, `[00:05:40]`–`[00:06:30]`):**
  - Never put 3+ sequential camera moves on one null. Put 2 keyframes per null, parent Null 1 -> Null 2 -> Null 3...
  - **Overlap Rule:** Start the next null's movement *before* the previous null finishes moving ("no dead spots / no complete stop").
- **Mistake #2 — Graphs (`[00:01:10]`, `[00:05:20]`, `[00:08:50]`–`[00:10:00]`):**
  - Use Easy Ease (`F9`) + Speed Graph (centered peak) or Value Graph (`Right-click Position -> Separate Dimensions` so Value Graph handles are editable).
- **Pre-composing Warning (`[00:02:40]`, `[00:10:30]`–`[00:11:10]`):** Pre-composing rasterizes like a screenshot; zooming in degrades crispness of text/vectors. Instead, parent sub-elements to a primary element or null.
- **Shortcuts:** `Ctrl+Alt+Shift+Y` (New Null Object), `P` (Position), `R` (Rotation), `U` (Show keyframes), `Shift` while dragging (10x faster movement), `F9` (Easy Ease).
- **Motion Blur (`[00:06:30]`, `[00:08:30]`):** Motion blur on Null layers does nothing—enable Motion Blur on the actual child layers; shows Composition Settings -> Advanced motion blur settings.
- **Guides:** Proportional Grid (`[00:04:50]`) to center targets.

## Complete Timestamped Transcript
[00:00:00] so I've made hundreds of edits with crazy camera movements and some with buttery smooth movements But how two years ago I made a camera movement tutorial that reached half a million views And since then I've seen this
[00:00:10] method be used everywhere But I still see editors making the same two mistakes that make their movements feel stiff and cheap So before I break down this edit and show you the method in action let me show you exactly what those mistakes
[00:00:20] are and how to fix them Boy if you don't mistake number one key frames you're putting way too many key frames
[00:00:30] on one layer which makes sense Like how else are you supposed to keep the movement going well instead you want to use nles A null is basically a layer you can connect other layers to and control
[00:00:40] them So let's say this first null has two key frames creating one smooth movement Instead of adding another set of key frames to that same null you can parent it to a new null then create your next movement
[00:00:50] on that one And here's the important part Start the second movement before the first one completely stops Now the movements overlap and flow into each other instead of moving stopping
[00:01:00] and moving again And for this type of editing that's what you want constant movement guys because those little dead spots are usually what makes your edits feel stiff and cheap and welcome
[00:01:10] Now the second mistake graphs You're either using the wrong graph or not using a graph at all Your key frames tell After Effects where the movement starts and ends The graph controls
[00:01:20] how you get from one to the other also how fast it starts how fast it ends and basically how smooth the entire movement feels I made a whole video breaking down graphs So I'm not going to get insanely deep into
[00:01:30] it because now I'm going to break down my actual edit and show you both of these things in action And while we do that I'm also going to answer some of the biggest questions you guys left on my original camera movement
[00:01:40] video Okay so before I start with the tutorial or whatnot here's the edit So theoretically I think the moral to the story is that guys if you create content and you do great [ __ ] and you believe in yourself and
[00:01:50] you're creative doesn't matter You never know who's watching Generally you never know who knows who who knows what And with social media nowadays [ __ ] just pop up on people's feed So if you do cool [ __ ] great
[00:02:00] [ __ ] Put it out Don't worry about your followers or if you're getting 10 likes If you're doing content and you believe in it it's sick and you have dreams Put
[00:02:10] it out You never know where you're going to be 4 years from now Pretty cool Pretty inspirational I know I'm basically going to be breaking down this scene right here So first let's set up the scene
[00:02:33] Okay so we're here I basically built the UIs or whatever which is three of them right here They're separated in different colors Technically
[00:02:40] we can make this easier by just pre-omposing each one but you lose quality if you try and zoom in really closely Now for this scene as you can see we don't really get closer than this So technically it would
[00:02:50] still work but what I like to do is um just attach all these layers to one thing which I'm attaching it to this profile picture thing And now I can like move it So technically it's being used
[00:03:00] like a null basically So I'm going to do the same thing with the other layers And now I'm going to grab the main properties and set it to 40 And now basically we just move them where we
[00:03:10] want They're kind of in the wrong order It's all good We're going to put it like this Bring this one right here And tent we can do we can even rotate these a little bit So whenever we do the camera animation or whatever it also
[00:03:20] moves and looks a little bit less stiff If that makes sense I know I'm working with a bunch of layers but hopefully you're understanding what I'm doing So here's what you got to do So you make a null You can go to layer new
[00:03:30] object or press Ctrl Altshift Y And you're going to attach all your layers to that null In this case I have way too much layers but like I did earlier is that
[00:03:40] I attached these layers to one layer So now we have these profile picture layers that have none attached to it Those are the ones we're going to attach to the note I know I
[00:03:50] basically just made it 10 times more complicated I'm trying to have everyone follow along and understand this completely So we're going to go back everything and I'm just going to pre-ompose them just to
[00:04:00] make it way easier to understand I just realized I spelled this wrong Subscribe So boom We have three I guess images that
[00:04:10] we want to animate this to So I'm still going to make them small And now I'm going to put them like this There you go And now we make the null layer new null object So now as you can see we
[00:04:20] only have three layers to work with So you're going to have to highlight them You can press on the top one press shift and then select the bottom one so they all select And then you're going to grab this pick whip tool It doesn't matter which one you do
[00:04:30] I just like to do the top one And you're going to put it to the null Once you do that as you can see they all get connected to the null So we can even name this controller I spelled that wrong Now we can use this null
[00:04:40] to basically do the animation So first thing I like to do is zoom into the first thing that I want to go to which would be this By the way you want to use this right here instead of trying to drag
[00:04:50] this because it's only going to drag that layer So you try and put it in the middle You can bring this proportional grid so you can kind of put it exactly in the middle Okay So now we press P and we go to the
[00:05:00] next thing which would be up here You can press shift and it goes faster by the way And boom We did say that this one was going to be slightly rotate So let's rotate a little bit And now on this new let's also
[00:05:10] do rotation So it looks kind of cool So it's going to look like that It's going to start moving weird now because we're introducing rotation but it's all good And this is what it looks like So now we want to highlight this
[00:05:20] Right click key frame assistant Easy ease Go to the graph editor And we're going to do a graph just like this So we highlight both of these Make sure it's like in the center And so now if you play it it goes like this
[00:05:30] I usually use the value graph which I would make like a graph like this But speed graph is okay Anyway so now we want to get to the third one right which is over here So instead of making another key frame over here and you
[00:05:40] do this and you try and like I guess go to it what you want to do instead is make another null layer new null object and then attach the old null controller and
[00:05:50] pick whip to the new null So now with this new null you can move it And so now we want to go around right here before the animation even finishes Position rotation Obviously if you don't have rotation on
[00:06:00] your animation then don't worry about this But this could also be for scale rotation and position Anyways I'm going to press U so I can see both key frames We're going to go over here And now we just move to the other one
[00:06:10] which is over here And it's slightly There it goes It looks It feels kind of weird to rotate it like this especially once you start um adding more nles on top of each other It gets a little bit harder to
[00:06:20] um control but as long as you move it it should be fine And then basically add the graph to this one as well And now if you play it as you can see now it's so smooth because the next animation is
[00:06:30] starting before this one even finishes And now we can grab everything and turn on motion blur By the way one tip about motion blur is that if you add motion blur to your nose it absolutely does nothing
[00:06:40] Motion blur only works on actual layers as you can see Yo by the way this edit ended up getting over a million views across my social media And I actually recorded the entire process of making
[00:06:50] it from scratch That full 4-hour breakdown is inside my one-on-one mentorship where basically I help you improve your editing grow your page and start getting highpaying clients So if you want to check that
[00:07:00] out the link will be in the description But now let's answer some of the biggest questions you guys left on this video All right so
[00:07:10] it's the next morning What's good y'all i'm going to do the Q&A I'm going to do the Q&A now Naughty Juan search This is the video that we're going to look at the comments
[00:07:20] So we have almost 500 comments Let's check them out Bro my PC crashed Bro the making multiple no layers is what was holding me back Thank you so much You're welcome Please don't
[00:07:30] die anytime soon 1 I need to learn AE Bro you got 100K at the end of the year 921 Feel free to subscribe Um I'm really trying to hit that 100K by the end of the year Hey
[00:07:40] we're at 100K Thank you guys This was honestly the best 3D camera movement tutorial I've watched Thank you Truly thank you bro Where's the questions though this guy is fearless No bro I get this comment literally
[00:07:50] on every single video I'm not fearless on Ignore these negative comments They don't know anything about it You're doing great Keep it up Am I tripping or am I not seeing any negative comments
[00:08:00] can you explain better because I don't understand [ __ ] You think I'm so into the app that even the most easy step could be simple for me but it's not So don't take anything for granted and
[00:08:10] maybe start thinking about every difficulties that someone can get through while editing this crap Thank you and close your channel What the heck i think this video though the one you're watching right now I think
[00:08:20] this one's I guess I would I would Oh my [ __ ] god Y'all pissed me the [ __ ] off See you Yo why are people just rude translate to English Oh
[00:08:30] never mind Nice New subscriptor Motion blur configurations I gota let me open up After Effect Okay we're here Let's go to composition settings We go to advance and then here are my
[00:08:40] motion blur settings I'm not sure if these are the defaults I don't think it is I think I moved it slightly So yeah feel free to copy All right back to the comments When I love you so much I was wondering why the [ __ ] I can't use grab
[00:08:50] on position Ooh this is a really good question actually Okay so let's make a little animation key frame over here We move it to the right So if we play it we got that And now if we want to add a graph to position
[00:09:00] right we right click key frame assistant easy ease You go to the graph but as you can see you can't add the graph This is weird I don't know why it's like this There's two things that you can do Number one you
[00:09:10] can right click go to speed graph and then you can use the speed graph right we can do like a middle graph like this And now boom Or you can go to this position right here right click separate
[00:09:20] dimensions And if we go back to value graph you should be able to add a graph Now I don't know why it does that It's lowkey kind of annoying Hey Juan can you tell me why you don't use speed graph why you choose value
[00:09:30] graph because I use speed graph which gives me the same result Um okay So good question There's not like a big answer to this They're both the same to be honest but I feel like I have more control
[00:09:40] if I'm using the value graph cuz like I can do this sometimes I use this graph sometimes I use this graph So I think maybe I'm tripping but there's just more variations with graphs that
[00:09:50] you can do if you use the value graph But with the speed graph I mean you can basically do like 90% of things I know you can also like make this go up which is like kind of similar what I just
[00:10:00] did with the value graph but I just don't understand this just because I don't use speed graph but if you're a beginner then I would recommend you use the speed graph just because it's easier and I think also easier to understand
[00:10:10] and easier to control like you basically just slide these you know the tutorial is amazing but in the middle of this video I feel like you can make this video shorter Do you guys like shorter or longer videos i think the people who
[00:10:20] don't know me prefer shorter videos because they want to get straight to the point I don't know shoot let me know in the comments So what if you put the text layer in a comp can I still achieve the same effect i really don't like too many layers in my
[00:10:30] timeline Yes Basically like what I did in this video where I made a pre-MP of stuff and then I moved it You know we had a bunch of layers The thing with pre-MPS is that it acts like a screenshot So
[00:10:40] let's say I have this thumbnail and let's say we scale it down here and then pre-ompose it Now it it's almost like we screenshotted this So if we try to scale it back up as you can see the quality now is bad
[00:10:50] Why does this matter well because sometimes you might have text and text actually like if you zoom in it's super crisp Look at that You see that's what you want And sometimes let's say you do
[00:11:00] write your text and you pre-ompose it and now you try to animate or whatever and let's say you want to get closer to it As you can see now the edges aren't sharp anymore So that's I guess one issue of
[00:11:10] pre-omposing Anyways that's going to wrap up the video This is the fourth weekly upload Yo I'm lowkey on the grind right now If y'all want to continue these weekly uploads show some love It's free Also
[00:11:20] let me know if there's any other videos you guys want me to make Drop them in the comments Comment something Let me know what you think about this video Engage Be a human All right I love y'all Deuces
[00:11:31] I think about it Now I'm your
[00:11:40] arms and I can't find my way out
