# Video 09 — Step 1: Metadata, Description, Settings & Full Transcript

## Metadata
- **Title:** Apple Style UI Shape Morphing Tutorial in After Effects
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=y5Q-AhxPh9A
- **Video ID:** `y5Q-AhxPh9A`
- **Duration:** 16:41 (`1001000 ms` / `1000.2 s`)
- **Published:** 2026-02-25T21:01:35Z
- **Views / Likes:** 302,608 / 15,892
- **Chapters:** None listed in YouTube metadata/description.

## Links (Project Files / Assets / Tools)
- 1-1 Mentorship: https://wanscreatorlab.com/
- Store: https://naughtyyjuan.shop/
- Luma AI Dream Machine: https://lumalabs.ai/naughtyyjuan
- Icon resource named in video: Flaticon (for high-res PNG icons)

## Full Description
```
Apply to be my 1-1 student: https://wanscreatorlab.com/

In this video i teach you in depth how to make Apple Style Ui shape morphing, these can be used for saas explainer videos or for any other motion graphics. In this video i specifically make an Apple Music morphing animation.

My Store: https://naughtyyjuan.shop/

Visit https://lumalabs.ai/naughtyyjuan to try The Dream Machine for free!

Follow me on Instagram:  https://www.instagram.com/naughtyyjuan/

#AfterEffects
#MotionGraphics
#UIAnimation
```

## Extracted Plugins, Presets, Shortcuts, Numbers & Settings
- **Plugins:** No plugins required! Uses **Prime Tools** (`[00:00:40]`) optionally for one-click shape layer creation.
- **Core Shape Morphing Rule (`[00:01:00]`–`[00:02:00]`):**
  - Never morph by unlinking `Transform -> Scale` (it distorts/stretches border-radius!).
  - Always animate `Contents -> Rectangle 1 -> Rectangle Path 1 -> Size` (unlink `Constrain Proportions` lock) + `Roundness`!
  - Circle -> Square: animate `Roundness` from max (e.g. `100+`/half-width) down to subtle rounded corners (not `0`).
  - Color shift: keyframe `Contents -> Rectangle 1 -> Fill -> Color` simultaneously with `Size`/`Roundness`.
- **Background (`[00:07:20]`):** White / off-white grayish solid layer.
- **Album Cover Corner Rounding (`[00:14:20]`–`[00:14:50]`):** Shape layer matte using `Stencil Alpha` blend mode, keyframing `Roundness` in sync with the main card morph.
- **Nulls (`[00:11:41]`, `[00:13:00]`):** `play thing` null, `airplay button` null, `main null` to scale/position groups cleanly without breaking relative alignment.
- **Motion Blur (`[00:14:40]`):** Enabled on layers.
- **Shortcuts:** `UU` (open path/shape properties), `U` (show keyframes), `T` (Opacity), `Shift+Drag` (perfect square), `Ctrl+Drag` (center), `Ctrl+D` (duplicate).

## Complete Timestamped Transcript
[00:00:00] have you ever seen these shape morphing animations and wondered how is this even made well in this video I'll show you how to create smooth Apple style shape morphing in After Effects and don't worry
[00:00:10] I'll break it down in the simplest way possible so you can actually understand no plugins required just clean motion let's do it in this video I'm going to be creating this Apple Music UI morphing animation
[00:00:20] so let's get started yo so first things first I got to show you how to actually morph the shapes which to morph shapes we have to use a shape layer some people use solid layers and try to morph stuff like that and
[00:00:30] it's just not possible like that or maybe it is but you're just over complicating things so first we go to layer new and then we go to shape layer or if you have my plug-in prime tools and you can just
[00:00:40] make a shape layer by clicking this button okay once you have your shape layer you go up here and as you can see we have some options here you have the rectangle tool rounded rectangle tool ellipse tool polygon tool and the star tool now
[00:00:50] for shape morphing you only want to use the rectangle tool i personally use a rounded rectangle tool just because it's rounded and it kind of fits the apple aesthetic as Apple always has rounded corners
[00:01:00] and then from here you can go to the contents rectangle one and then you have access to your size position and the roundness of your shape or whatever now what some people do whenever they try
[00:01:10] to do shape morphing is that they just go to scale and they turn this off and if we create a key frame and make it like this that's what they do now I don't know if you can tell but it's kind of like ruining
[00:01:20] the shape at least the the corners are not like rounded like they should be so instead of doing that you should go into your contents rectangle rectangle path one and right here
[00:01:30] where we were just at you move this size don't move the other size of the layer or whatever use the actual rectangle path to do your morphing if you scale this up obviously it scales everything at once
[00:01:40] so it has this little locking mechanism thing which if you disable this by clicking on it you can actually change how it looks and as you can see the corners
[00:01:50] are not being messed up by this this is actually how you do the proper shape morphing like this is actually it it's so simple yet some people over complicate these things and so
[00:02:00] from here you just have to key frame whatever you want so let's say we go back to this square this is going to be our first key frame and then we go over here and let's say we want to make it I
[00:02:10] guess skinny like this for some reason and you just have it wherever you want and now if you play it it'll basically morph into the shape and obviously with the right graph it would look
[00:02:20] really smooth i know it's crazy but it is literally that simple now what if you want to make a circle cuz there's many UIs where you would want a circle and it's as simple as just bringing the roundness
[00:02:30] all the way up which you will get a circle and if you play it as you can see it still morphs into that let's say you wanted to morph from a circle to a square you would also key frame
[00:02:40] the roundness so we go over here let's delete this key frame and let's just bring down the roundness to zero and then let's go ahead and add a graph to this and as you can see
[00:02:50] it now morphs from a circle to a square which typically if you're making a square like this you don't want it to be fully squareish you still want it to be a little bit rounded like this so it
[00:03:00] would look like this and for shape morphing what makes it look really cool is that sometimes it shifts colors as well so it looks like the icons are just shifting when in reality it's just
[00:03:10] this shape layer moving so let's say we go from this square we key frame size and roundness and then we want to make like a like a task bar or I don't even know what the name of
[00:03:20] this is so we would have something like this that she morphs into this right or maybe we do it even faster so it looks a little bit more like seamless obviously we would have like PNG icons
[00:03:30] and text and all that that's what sells I guess the UI and like I said another thing that also sells it is changing the color which you can do it exactly in here so you
[00:03:40] go to rectangle you go to fill and right here you have a color which you can also key frame but let's put this key frame at the beginning and then let's say over here maybe we're doing a
[00:03:50] UI for like I don't know let's just change the color to like gray or let's change it to red so it can contrast the background press okay and then let's use the same graph now when we play it
[00:04:00] it shifts color as well so it's almost like it's changing icon if that makes sense and obviously what sells it even more is having you know pictures icons text
[00:04:10] and not only that but having like a little bounce animation around this right here once it's like starting to shape into the next shape UI and if we kind of dissect one of my edits\n[00:04:20] where I do this shape morphing we have basically this like rectangle or whatever but it starts to shape lower you know what I mean and it it changes colors at the same time and while that's
[00:04:30] happening the icons and the text are just a key frame with opacity and right here we have another example this is happening and as you can see the color is shifting
[00:04:40] and the shape is also changing and now it changed to this button or whatever which then you know they click on it and then it changes to this other like Discord
[00:04:50] UI type of thing which all this thing is just one shape layer this is one shape layer this is the same shape layer and this is the same shape layer it's just shifting
[00:05:00] colors and there's different icons on it if that makes sense oh I ain't going to lie i'm ready with this so obviously I wanted to work on a UI
[00:05:10] for this video but I was thinking of what I should do so I was just clicking around my phone and so we're going to be making this UI right here and I don't know if you can see this is a screen recording for my phone by the way once
[00:05:20] you click on it it becomes bigger you know what I mean so we're just going to be doing this animation right here so we're basically going to be building this scene just a little bit different so let's get started
[00:05:31] i'm going to put this on a different composition just so I can kind of go back and forth and look at it okay so the first thing we got to do is obviously do the UI we're going to make a shape layer we're going to get
[00:05:40] the rounded rectangle tool and let's make a square if you want to make a perfect square you want to press shift while you're dragging and also if you want it to be centered you want to press control at the same time
[00:05:50] and as you can see now it's centered and it's a perfect square so let's make it around this size let's center the anchor point and center the square and now we look back at this
[00:06:00] because reference is one of the most important things so you'll see that the roundness is way more pronounced I guess you would say so let's go ahead and increase the roundness i say to around right
[00:06:10] here probably a little bit less if you want to be perfect technically you can import this and layer it on top of here so you can actually get it right it's not really that important quick pause i know you're enjoying this fire tutorial
[00:06:20] but let me tell you about Luma AI cuz they're the sponsors of today's video and they looking kind of tough this is Luma AI's dream machine and they just dropped something called Ray 3 modify which honestly fixes
[00:06:30] the biggest issue with AI video with Ray 3 modify I can reinvision any scene however I want and the crazy part is that the performance stays the same but you can completely change the look of any
[00:06:40] shot which is kind of crazy with modify I'm not guessing anymore i'm actually directing this is huge for things like music videos short films or VFX passes especially if you want big production
[00:06:50] value without a massive budget you guys already know that AI is getting bigger and it's not going anywhere anytime soon so it's either you learn how to use it as a tool or you get left behind if you want to try out Dream Machine
[00:07:00] for yourself link is in the description or you can scan this QR code but anyways back to the video and instead of making it I guess this glass type of thing I'm going to go back to the simple white
[00:07:10] background just cuz I feel like that's a little bit more cleaner in my opinion i like this glass effect but I think it's uh a little bit too much and it wouldn't make sense if like this is the screen
[00:07:20] you know what I mean or maybe it would but it's all up to you so we're going to make a solid layer we're going to put it at the bottom and let's make this white maybe a little bit grayish and now we basically want to get the profile picture
[00:07:30] and all these icons the text obviously we do it in After Effects this little play button these little icons let me put you on game if you want to get free PNG icons are super high quality I
[00:07:40] recommend going to flat icon and in here you can basically search for whatever icon you want so if we're looking for this little play button thing we literally just type play button search and as you can see we get a whole
[00:07:50] bunch of super high resolution play buttons which the first one looks like it's perfect then right here you have the resolutions of it obviously you would choose the biggest resolution and then just download it i'm not sponsored by them i
[00:08:00] think this is just a great website so I'm putting you guys on and just for that I think you guys should go down below and give this video a thumbs up i'm pretty sure if you're still watching you're enjoying this video so give this video a thumbs up i mean
[00:08:10] it's literally free and while you're at it if you're new to this channel make sure to subscribe i post a lot of cool After Effects tutorials anyways back to the video obviously here now I have to get the profile picture the text the icons
[00:08:20] and put them all right here make sure to get the highest resolution icons as possible just because if you zoom in you don't want any pixelation and for stuff like this where it has an icon but it also has like a little button or
[00:08:30] whatever we can actually just make a shape layer and in this case we can actually I guess use the ellipse tool and make a circle into the anchor point and let's have this around right here maybe a little bit bigger
[00:08:40] you know what let's go ahead and just duplicate this freeze frame it copy paste bring the opacity down and then let's basically align it kind of like this and yeah
[00:08:50] this circle was supposed to be a little bit bigger there it goes and so now I'm just going to get the album cover put in this text add this icon and these as well so I'll be right back
[00:09:04] yeah yeah i'm in the back baby
[00:09:10] tearing it up never and there it goes this is the look that I want to go with now that I think about it it kind of looks like an Apple Watch
[00:09:20] like thing especially with the dark mode which this isn't even like an Apple thing but it lowkey should this looks really good actually but basically here goes the first UI out of two and now
[00:09:30] that I think about it this technically was supposed to be smaller let's make a new attach but the background to it and then let's just make it smaller maybe a little bit bigger okay and now from
[00:09:40] here we basically want to shape morph it so we get this main shape right here and we press U twice so we get this turn this off make a key for size and roundness press
[00:09:50] U so we get the key frames right here and now we go to somewhere where we wanted to shape it so around right here maybe let's actually bring this over here and then it should get bigger and wider
[00:10:01] a little bit thinner if we need to adjust it later we can let's make the corners less rounded maybe a little bit like this and now we just basically add a graph to it
[00:10:10] and there you go and now from here we basically adjust the rest and now that I'm looking at it let's make it bigger actually like this and like this like this and then we get this okay and
[00:10:20] then now we basically have a new canvas and so now we want to basically shape everything around but looking at the reference we see that the album cover gets bigger but stays in place
[00:10:30] and we're going to do that also the text but it kind of changes a little bit does get smaller because there's a feature on it and then the play button and stuff it stays in place but now that I
[00:10:40] think about it it should technically be playing so it should not be a play button it should be it should be like the pause button you know what I mean maybe we'll change that later actually no let's change that right now so if we
[00:10:50] put pause on here uh let's go with this one download all right now we make it smaller let's go ahead and make it white and let's place it right here
[00:11:00] let's remove this little There it goes that looks kind of weird make it smaller why does that look weird i think these need to be a little bit closer to each other
[00:11:10] there it goes that looks better all right so now since it's morphing like this now we want to change stuff around we want these basically to just get bigger and at this point let's just scale
[00:11:20] them all at the same time which to do that we want to use a null but as you can see these are all attached to that null that we made to scale everything down so we're going to have to do a little bit of math here okay
[00:11:30] let me change these all right and basically all of these pink ones and I guess now this thing so this should go down here let's make this pink lavender no not lavender
[00:11:41] there you go and now we make a null and then let's name this null clay thing i don't know now let's get all of these and basically
[00:11:50] attach them to that and then we attach this to the main null so now yeah it should be there okay and now with this we can scale this up as you can see so we're going to make a scalp
[00:12:00] and position key frame and then I'm going to look at the previous key frames that we did just so we can stay at the same speed make this bigger and it should go lower around right
[00:12:10] here uh a little bit above actually not that big because we need this volume thing and this air play so maybe we'll move this around but this is basically where it should be at
[00:12:20] we highlight them add the same graph and now we get something like this you see and now we basically do that with everything else so now with this technically this is supposed to be getting bigger now
[00:12:30] so scale position and how big should it be so it basically takes the whole top half so we scale this up and something like this and it's at this
[00:12:40] graph and there it goes and now we need to bring the name slower basically also the little airplane thing kind of just like fades away but it does kind of move down a little
[00:12:50] bit so since all of these are individually made we want to basically attach everything to either each other or into a null which I'm going to basically use a null null i'm going to call this
[00:13:00] what is it called air play but and now let's get everything that goes under including this let's attach it to this and then we attach this
[00:13:10] to the main null up here let's actually rename this to main null and now it also has this gray button which is down here not sure why let's put it up here here and let's also make
[00:13:20] it orange and let's attach this to the airplane button and now using this null as you can see it moves the whole thing so let's look at these key frames that we did before so it's starting here
[00:13:30] position and then it should kind of like position well that technically right here it should position up because this whole thing is just scaling this is it's on the top right that's why it's
[00:13:40] going down so technically it should go like up so let's bring it up over here and let's also increase the scale a bit just like this and it's at the graph there it goes and
[00:13:50] basically it's just going to fade away so we're going to grab all these press T for opacity go to the end bring it to zero grab all these key frames and add the graph so
[00:14:00] there it goes and technically we want the album cover to be on top cuz as you can see it's kind of like behind it so let me actually just search for that let me click on it let's rename this album
[00:14:10] cover and then just put it all the way at the top right here so it gets on top of it and now we have something like this this album cover is a little bit too rounded i had previously added a shape
[00:14:20] layer and then I used and then I went to blending mode and did stencil alpha so I can use the shape layer to just move the roundness so basically we want to make it less rounded now so let's
[00:14:30] look at where the first key frame is at over here let's put our timeline there and then let's go to that comp and now we at that exact same moment or time stamp we go to roundness key frame
[00:14:40] it now we go back go to the end of it go back and now let's make this like this and then let's do this in graph and let's turn on motion blur if we play it
[00:14:50] there it goes it gets bigger and then this is where we can see that this is a little bit too wide so technically we go over here and just make it a little bit skinnier where it matches something like that
[00:15:00] let's highlight this add a graph again cuz every time you adjust the key frames it does move the graph slightly and let me actually make this less rounded all right let's see how it's looking there it goes now
[00:15:10] we basically just need to add the text going up which you kind of get the point of it it's pretty simple it's just I guess like very timeconuming okay so now we're just going to
[00:15:20] basically bring up the text and then also add like this timeline or play thing whatever these numbers this star this volume thing
[00:15:30] these icons and this which I basically kind of showed you how to make it this will basically be a shape layer even this thing right here would be a shape layer this would be a
[00:15:40] shape layer this technically could be the shape layer but I'm just going to find an icon and these are just icons that you can go on that website that I told you about these are text layers text
[00:15:50] layers and yeah pretty simple wish I can buy time i wish I'm at least like been waiting since you flew in been thinking and
[00:16:00] pursuing i see life is shaking that [ __ ] moving been thinking you should move in his maiden have a few kids why the And there you have it i actually ended
[00:16:10] up adding the lyric part just so I can post it on Instagram and this edit ended up going pretty crazy at 1 million views and 100,000 likes if you want to learn how to make more clean Apple Star UIs give this video a thumbs up let's
[00:16:20] get to 7,000 likes and I'll drop another tutorial for y'all make sure to subscribe and turn on the notification bell so you don't miss any new uploads also if you want to be one of my students and learn more about editing DM me on Instagram
[00:16:30] shout out Luma AI for sponsoring this video and I'll see you guys on the next one deuces
