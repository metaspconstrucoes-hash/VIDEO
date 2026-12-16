# Video 10 — Step 1: Metadata, Description, Settings & Full Transcript

## Metadata
- **Title:** ULTIMATE Text Message Animation + 3D iPhone Tutorial
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=l4YUtf3aH54
- **Video ID:** `l4YUtf3aH54`
- **Duration:** 20:59 (`1259000 ms` / `1258.7 s`)
- **Published:** 2025-10-21T20:00:02Z
- **Views / Likes:** 220,781 / 10,119
- **Chapters:** None listed in YouTube metadata/description.

## Links (Project Files / Assets / Tools)
- iMessage Bubbles & iPhone 17 3D Model ($4.99): https://payhip.com/Naughtyyjuan
- Naughtyyjuan Method Form: https://forms.gle/epZ1mhz6GvkfrU4m8
- Private Editing Community (Patreon): https://www.patreon.com/naughtyyjuan
- Links: https://linktr.ee/Naughtyy.juan

## Full Description
```
ULTIMATE Text iMessage Animation + 3D iPhone Tutorial

Learn how to create Apple-style motion graphics in this full tutorial! I’ll teach you how to recreate the viral iMessage bubbles animation and add a realistic 3D iPhone animation using After Effects. Perfect for editors who want to make cinematic, professional, Apple-inspired visuals.

Buy my iMessage Bubbles & iPhone Model
► https://payhip.com/Naughtyyjuan

Learn The Naughtyyjuan Method: https://forms.gle/epZ1mhz6GvkfrU4m8

Private Editing Community
► https://www.patreon.com/naughtyyjuan

Other of my links!
► https://linktr.ee/Naughtyy.juan

#AfterEffects #AppleAnimation #iMessageAnimation #3DiPhone  #AppleStyle #UIDesign
```

## Extracted Plugins, Presets, Shortcuts, Numbers & Settings
- **Screen Comp (`screen bubbles tutorial`, `[00:00:50]`):** `1350 x 2868` (iPhone screen aspect ratio, 4K/2K scaled).
- **Font (`[00:06:00]`–`[00:06:20]`):** `Arial Regular`, size `100` (for 4K) or `51` (for `1350x2868` comp).
- **Bubble Stretching (`[00:06:30]`–`[00:07:20]`):** Mask left edge -> Pre-compose -> duplicate -> mask right edge -> shift X so text starts where curve begins -> Pre-compose.
- **Bubble Animation (`[00:08:00]`–`[00:10:30]`):**
  - **Flow** plugin (or `F9` Easy Ease + Speed Graph shifted left for fast snap-in, slow settle).
  - Stagger/offset each message layer (`1–2` frames or beat-synced).
  - Place message layers directly above background (below keyboard/header PNGs).
  - Motion Blur ON.
- **Part 2 — Element 3D (`[00:11:10]`–`[00:17:30]`):**
  - Solid + **Element** (`Video Copilot Element 3D`), `Custom Layers -> Custom Texture Maps -> Layer 1 = screen bubbles tutorial`.
  - Scene Setup: import iPhone 17 model, `Normalize Size`.
  - Camera glass: `Physical Glass`, Refraction color black, Blend Mode `Add`, Opacity `10%`.
  - Screen material: Diffuse = `Custom Layer 1`, Illumination intensity up; Glossiness `100`, subtle Reflectivity; Environment `Basic 2K`.
  - Camera: `35 mm` (`Layer -> New -> Camera`), 3D Null stacking (Null 1 -> Null 2) with `P`, `R`, `S` + smooth graph ("NaughtyyJuan method").
- **Part 3 — Blender (`[00:17:30]`–`[00:20:30]`):**
  - Render Engine: `Cycles` (GPU).
  - World color: Black; delete floor.
  - Lighting: Area Lights (`Shift+A -> Light -> Area`), Power `1000`–`2000`, `Object Constraint -> Track To` phone.
  - Shading: drag rendered screen video into Shader Editor, connect Color -> `Base Color` AND `Emission`; enable `Auto Refresh` and increase `Frames` (e.g. `200`).
  - Auto-keying (`I` / `R`) on phone controller box.
- **Shortcuts:** `Ctrl+I` (Import), `Ctrl+Y` (New Solid), `S`, `P`, `R`, `M` (Mask), `V` (Selection), `F9`, `U`.

## Complete Timestamped Transcript
[00:00:00] do you want to make these Apple star visuals well you're in luck because in this video I'll teach you exactly how to create them three years ago I made this tutorial and it blew up but now Apple's announced iOS 26
[00:00:10] and I've rebuilt my previous assets in 4K including the new iPhone 17 model first we'll start with the iMessage animations i've been doing these since 2020 alongside the 3D iPhone animation
[00:00:20] and lately they've been blowing up on social media so yeah I'm the perfect guy to show you how it's done so welcome to my After Effects we're going to make a new composition and let's name this
[00:00:30] screen bubbles tutorial as in the width and height this is where you want to basically do whatever you want some people might be here because they just want to make a one by one square
[00:00:40] video with no 3D phone and some people are here because they want to make a screen that goes onto a 3D phone and then that's animated so for us we're going to choose that second option so
[00:00:50] as in the width we're going to put 1350 and for the height we're going to put 2868 i know it looks like a super random aspect ratio
[00:01:00] but this is the aspect ratio for the iPhone screen in 4K for your frame rate this is up to you but I'm going to stick with the default duration doesn't really matter so we're just going to press okay and
[00:01:10] now we're in the composition okay from here you have many options so this whole video consists of multiple parts and right now we're focused on the text bubbles
[00:01:20] which there's many ways you can make or get iMessage bubbles which uh I'm not the best with explaining this so uh editor Juan is going to come in and uh explain all
[00:01:30] that there are many ways to get iMessage bubbles you can make your own or even grab some from Google and mask them out but 3 years ago I released a bubble pack for just $2 and people loved it even though the quality
[00:01:40] wasn't the best but I've rebuilt them now in 4K resolution as well as the new iOS 26 version which honestly I'm not a big fan of i prefer the old ones but you get to choose it
[00:01:50] also contains the top info and keyboard for both versions and it now comes in light and dark mode and to make it even better it comes with my project file so you'll be able to customize everything much easier you
[00:02:00] can find them on my store for $4.99 all right he explained it really well once you have whatever option you have then do that since this is my tutorial I'm going to use my
[00:02:10] assets so I'm going to go ahead and press Ctrl I and here I have my new iMessage bubbles like I mentioned we have the new iOS 26 version or the we're going to go with the new iOS
[00:02:20] version so in this folder we're going to have four images i personally want to do this in light mode so I'm going click on this keyboard thing import it once we import it I'm going to drag it into here which
[00:02:30] I just realized it's a little bit big the reason it's big is because I guess this is the actual 4K one our composition is the standard I guess so you can decide if you want to use the standard
[00:02:40] version or the 4K version if you want to use the 4K version you can just go to composition composition settings and change the width and height to with this images and that would be 4K cuz I think this is 2K
[00:02:50] or I'm really bad with numbers i know I'm the editor but I failed math which in this case I'm just going to fit it to my composition so I'm just going to press fit with Prime Tools
[00:03:00] which this is my plug-in/script i'm not going to promote it right now uh let's focus on the tutorial all right so you'll see that we have a black area right here the reason is because it's actually transparent so the
[00:03:10] background is PNG and the reason I did this is because whenever you're making the iMessage whatever thingy you don't want them to be in front of your thing if that makes sense and what I'm going to do from
[00:03:20] here now is I'm going to make a solid oh by the way I forgot to say you don't need prime tools to fit it you can just press S on the layer and bring this down like so or you can right click on your
[00:03:30] clip go to transform and put fit to comp okay so now we're going to make a solid layer to put in the back personally since I'm cool like that I can just use prime tools and change the color right here but since you don't have prime
[00:03:40] tools we're going to go to layer new and solid or you can do control Y and from here you're going to click on this thingy and we're going to put it on this white on the bottom just so it's the exact same color and
[00:03:50] we're just going to bring this to the background now as you can see this is looking more like a screen as y'all can see the name on here says one your name is probably not one or your customer name is not
[00:04:00] one so you may want to change this if you bought my iMessage bubbles you should have a project file in here which you can go in there and fully customize the name as you wish but
[00:04:10] I don't feel like going over there and doing all that i'm just going to change it here so if we hide the background there's like a little bubble thingy which is white but you can't really see it with this so technically
[00:04:20] what I'm just going to do is I'm just going to change the name and add text here so I'm going to put name and we're going to want to change this to black so let's just click on here and so technically we can come to the
[00:04:30] picture of this grab this and then do this and then just subtract it which will delete it from there and then we can just hack our way into
[00:04:40] putting the name there okay now let's go ahead and delete this and then put subtract it might seem a little bit confusing it's not trust me sorry for interrupting but
[00:04:50] I've updated the files now so you don't have to do any of this adjustment or masking because I've separated everything for you so now when important just select them all and they should also be in the correct place also included multiple name play
[00:05:00] sizes you're welcome now obviously we might need a little picture so import picture you want in this case we're going to use this lovely dog
[00:05:10] and we're going to go up here and hold this and go to the ellipse tool and now you want to go towards the center click on it press control and shift and then bring it up and that'll be a perfect circle
[00:05:20] until like I guess you can't see anymore i'll select the layer press S and now you can put it on top of it and there we go but this is the
[00:05:30] ultimate text message animation plus 3D iPhone tutorial so this is going to be really in-depth okay so finally you can import your text bubbles which by the way this whole thing could be a screenshot
[00:05:40] so you don't necessarily need to buy from me you can just screenshot your phone and then just bring it to After Effects and then do all these changes like I did or if you're lazy you can just buy them okay so bring in whatever
[00:05:50] bubbles you have and from here this is where it's going to be up to you because obviously everybody is going to have things that they're going to have on their bubble so you know there's a few options on here i'm going to show you how to customize them let's
[00:06:00] actually write our text uh over here I have the font which you should be using aial regular which is a default everybody should have it and the text size should be 100 but that's not actually really
[00:06:10] accurate anymore because remember we switched the composition size you know this was originally bigger so this doesn't apply to us anymore unless you're doing it in 4K so the correct
[00:06:20] size if you're not doing it in 4K should be 51 now as you can see we don't have a bubble that kind of has this size right so now I'm going to teach you how to basically make the bubble fit your text
[00:06:30] number one you can use the project file but a lot of the times that takes too much time and I rather just do it with these images so I'm about to show you so we're going to click on the layer of the bubbles and what we're going to do is actually
[00:06:40] grab this masking tool and we're going to mask it out just like this then from here we're going to pre-ompose it but you can press on the layer go to pre-ompose and then click on here make sure this is uh
[00:06:50] enabled and press okay and it'll do the same thing except that prime tools does it with one click all right anyways once it's pre-composed we're going to actually do this again but just on this side duplicate it
[00:07:00] and on this top we're going to press M so we get the mask and we're going to delete it and then we're going to mask this side which now we can click on this press P and then bring it this way the
[00:07:10] text should start whenever the thing starts curving and then from here you can press V double click on your mask and then just drag this to this side and there you go now you have a customized
[00:07:20] bubble that fits your text and then we can just grab all these and pre-ompose them you know that's pretty much it now you'll basically just have to repeat that with however many texts you want if you don't want to go from the start I would
[00:07:30] just basically go into this composition by double clicking Ctrl + Crl + V and pasting everything over here and then bring it down over here put the text on top and then change your text from here and then you
[00:07:40] can basically put it over here and instead of adding you'll basically just double click and subtract it you know we're doing math now and there you go and then you would just pre-ompose
[00:07:50] this so now we have both of the bubbles and there we have the messages i message text editorial plus 3D iPhone ooh nice i need some like and subscribe all right anyways now we animate
[00:08:00] the text bubbles so I'm going to make this really simple i renamed all of these things and changed the colors just to make everything more organized and so I'm going to highlight the top text press shift or hold shift
[00:08:10] and go to the bottom one and we're going to press P for position we're going to make a key frame make sure I make a key frame for all of them we're going to bring this to the right and now once we're here we're going to just bring this down and as
[00:08:20] you can see it it would automatically make a key frame so we just want to go all the way down until we don't see any messages just like this and so now we're going to highlight these and I have
[00:08:30] flow this is a plugin this is not my plugin by the way this is though but it makes animating multiple layers really good this is not a promotion ad whatever i
[00:08:40] just really like it and so I would use a graph like this or like this and then just click apply and it would do them to all of them but if you don't have flow it's okay we can use the default After Effects one so we're
[00:08:50] going to highlight the key frames right click key frame assistant and easy ease or you can click F9 and now we can go into the graph editor let's use the speed graph we're going to highlight the bottom and then
[00:09:00] we're going to shift this to the left and then shift this all the way to the left and this is the same graph that we just made right here and you would have to do that with all of these key frames so so if I play it now we should get this
[00:09:10] but as you can see they all come up at the same time which does not look good so we're going to have them be a little bit offset i don't know if that was the right word to use i was just trying to sound professional so basically
[00:09:20] what's on top is what's going to show first so the bottom layers we just want to scoot them maybe one or two or depending when you want that message to come up so now it'll
[00:09:30] go like this you see now that looks way better [ __ ] I see what you did there maybe at the beginning you don't want it to show so let's actually bring this
[00:09:40] back and actually now that we have all of these this is where we're going to have to bring these text all the way under but not all the way so basically on top of the background
[00:09:50] because if you put it on the bottom it's hiding it you know so we want to put it on top of the background so they don't show on here you know they don't show on top of the keyboard and stuff so now you'll get
[00:10:00] this as you can see or like I said it all depends how you want it so if you want this to go first and then this one comes up and then a few seconds pass and then this one comes up and then this one comes
[00:10:10] up you know it's it's all up to you this is where you put your own stuff into it but whenever you're happy with your results you can now do the most satisfying part which is turning on motion blur
[00:10:20] so let's go ahead and turn this on and now we're going to grab those text messages and turn on motion blur as well whenever you play them as you can see there's motion blur which makes it look so fire now on your
[00:10:30] text you can add little shakes on individual ones or you know do little rotations do whatever you want with them to be honest this is where you let your creative freedom go wild
[00:10:40] and whenever you're done with that we are ready to go into the next step which is now actually putting this screen on an iPhone
[00:10:50] okay so now we're ready to put the screen that we just made into an iPhone 3D model but before we do that we do need an iPhone 3D model so editor Han is going to tell you a little bit more about that
[00:11:00] now this is where you find your 3D model you can look for some online but this is my new iPhone 17 3D model built specifically for this works on Element 3D and works and looks even better on Blender just look at these animations
[00:11:10] I did all right with that being said let's get started so I made a new composition called iPhone animation if you want to create a new composition you can go to composition
[00:11:20] new composition and then rename it to whatever you want and as in the 3D animation we're going to be using Element 3D as it's going to give us the best results in After Effects element 3D is a plugin and it's not a default in
[00:11:30] your After Effects and it's also not free but you know some people yeah if you have Element 3D we can get started if you don't later in this video I will teach you how to do the animation in a
[00:11:40] free software and it's going to look much better but for now we're going to create a solid go to layer new solid go to effects and presets and type in element drag the effect to your clip and now here is where you
[00:11:50] have two options but we just rendered out this animation but since we're already in After Effects we can link that composition so in this other composition this is where we have the animation and we can actually just drag this into
[00:12:00] our new composition now in the project we have the composition called screen bubbles tutorial we can just drag this to our clip here we have it we don't have to scale anything for now we're just going to disable it let's go back to our solid
[00:12:10] and then we're going to go to custom layers custom texture maps and in layer 1 you're going to click on none and then put screen bubble tutorial you can either import your composition or if you already rendered your video you can also
[00:12:20] add your video to here and it should be on here as well the benefit of having your composition being here is that you can actually edit the composition so if let's say you're animating the phone and it doesn't sync well
[00:12:30] you can actually go into the composition just change it and you don't have to render it out we're going to go back to the solid and now we go to scene setup and welcome to Element 3D we're going to go to import and from here import whatever model
[00:12:40] you have if you bought my model if you're lucky enough you can just go to Element 3D and right here iPhone 17 Element 3D we're just going to open this one up press okay and now you should have this phone right here which
[00:12:50] is a little bit too big so we're just going to normalize the size now as you can see the phone is black there's no there's no black iPhone 17 but for some reason I tried so hard to have the textures
[00:13:00] show up on here but for some reason it's nearly impossible with Element 3D it kind of sucks that's why after this I'm going to show you how to do this in the free software called Blender anyway so with my model you
[00:13:10] can actually customize it if you click here you should have all these options right here you should be looking at body color i know it's a silver color but this is what you change you click on this and then down here you have basic
[00:13:20] settings and we have diffuse color which if you click on this you can literally change it to whatever color you want even though Apple didn't make this green one you know what I mean but hey maybe you can make an Apple ad with
[00:13:30] a new iPhone color i don't know you could go to presets physical and here you have some of these effects or whatever if you want to get the silver one this metal diffuse thingy makes it really
[00:13:40] like fast and then this thing right here you can also change it by going down here back cover and you can also change it to whatever color you want but default actually goes well with the silver also the signal antennas are
[00:13:50] not supposed to be that color so we can go to signal antennas click on here and just change the color let's go with this and I know the cameras are like blacked out that's because it's supposed to be glass so we're going to go up here there's camera
[00:14:00] glass right here we're going to go to physical glass and then just drag this to the cameras and now they're going to look bluish which we're going to go to the settings go down refraction click on color and we're going to make this black press
[00:14:10] okay okay and then we're going to go to these advanced settings and change the blend mode to add and then from here you can bring down the opacity it is kind of like faking that glass effect and still having reflections i'm going to put this at 10
[00:14:20] and there you have it as you can see now it looks like glass the thing is you don't have to customize it every time whenever you're satisfied with the color you can just right click on the name and save as model preset name it to whatever
[00:14:30] you want press okay and now if you go to your favorites you should have this here if we close this out click on this you should always have it with your exact settings or whatever okay so now let's go ahead
[00:14:40] and change the screen we're going to click here go to screen and down here on textures you're going to see this diffuse box you're going to click on here we're going to click on this and right here on custom layer 1 as you can see this
[00:14:50] is our composition we're going to click on here and as you can see it should pop up right away sometimes with other element 3D versions it would just stay black but if you just press okay it should be fine over here so
[00:15:00] now comes the actual animating part you can go to world transform and right here you have world scale and you also have world rotations so if you click on here and you can rotate it if you're not familiar
[00:15:10] with these and they look a little bit weird what I recommend doing is just increasing this world scale and then we want to make a camera you could use pine tools but if you don't have it let's go to layer new camera for
[00:15:20] the preset let's just go with 35 then from here you want to make a null or go to layer new null make it 3D click on the camera click and hold on this whip tool and then let's
[00:15:30] select the null and now with the null press R and you should be able to move it with the normal and the normal After Effects settings from here it's really all up to you what you want to do so I'm
[00:15:40] going to select all these press S for scale press U so while these key frames come up now we can come over here now we can play it and then around right here maybe we can zoom in over here so now we can
[00:15:50] use scale but we're going to have to go negative for some reason it's weird and also let's press P add a key frame press U and then bring this back and now we can move this and kind of
[00:16:00] put it how we want and maybe let's go like this now we can grab this over here highlight these add a smooth graph now if we play it we get something like this looks
[00:16:10] really smooth and now if you want to move it again and you want smooth movement i would recommend making another null making it 3D click on the bottom null attach the bottom to the top go up here press P
[00:16:20] make a key frame press R make a key frame on all of these s make a key frame here now you press U to bring all these up we're going to shift these a little bit to the left and now we're going to come over
[00:16:30] here and now we can rotate the phone the other way you kind of just want to mess with it until you get the right look we're going to highlight all of these use a graph okay it's going too slow over here maybe we need to
[00:16:40] make these a little bit tighter there he goes we're having these smooth animations i'm using a naughty one method if you want to know more about it you can watch this video
[00:16:50] i literally put a lot of people on now for a little bit more customization the screen looks a little bit dim so we can actually go to the solid layer on Element 3D go to scene setup and we can actually go to presets environment
[00:17:00] basic 2K and select one of these environments and it will give your phone a nice reflection also since your screen was too dim you can go to the settings go down on illumination
[00:17:10] click this and we can bring the intensity up and you can make it as bright as you want also if you want your screen to be reflective and glossy you can scroll up to basic settings and bring up the
[00:17:20] glossiness to 100 go down and on reflectivity you just want to increase this to whatever you want you see this will be too reflective but you know I'll say like something subtle
[00:17:30] and now you get those nice realistic reflections and you should be good to go and now we're in Blender blender is free i've made all these animations with Blender and now I'm going to show you
[00:17:40] how to get the best renders click on general let's highlight this press X to delete you want to go to file if you bought my phone I would recommend you to go to append go to the folder and we have Blender and we have the blend file
[00:17:50] so if you press append you can go to collection and then you can click on one's iPhone 17 append and now you have this iPhone which before we do anything let's go here and let's change the render engine to cycles
[00:18:00] and if you have a GPU change this to GPU and if we go to the materials as you can see we should have the phone and all the textures should be perfect not like Element 3D and if we go to rendered mode
[00:18:10] let's actually go to this world color and let's make this black also let's go up here remove the floor i know it's too dark let's press shift A let's make a light let's make an
[00:18:20] area press S and let's scale this press G and then let's bring this up with your area light selected let's go to this light bulb and increase the power let's go with 1,000 and as you can see
[00:18:30] look at this quality bro let's increase the power to 2,000 look at that reflection for better lighting movement select your light go to constraints add object
[00:18:40] track two click on here and then select your phone and now whenever you move this it should just be looking at your phone at all times we can duplicate the light with shift D
[00:18:50] and now move this to a different angle we could even change the color of the light to give it this cool look let's go back to viewport right click here vertical split over here
[00:19:00] let's do shift A camera bring it over here let's make it bigger with S let's go to object and we just want to fix the rotation now
[00:19:10] on this side we can turn on this camera take this off set the camera where you can see the whole phone center it let's make this bigger and now you see this box around it this is the controller
[00:19:20] that moves the phone so to create a key frame we can press I and then we can turn this on so we have auto keying we go over here we press R and then from here you can animate
[00:19:30] the phone however you want to change the screen we want to go to shading we want to click on the screen and then right here this is where we want to change this you can open your files and drag in the video we rendered
[00:19:40] into here and now we can basically delete this by pressing X we want to bring this over here connect color to base color and then click on color again and drag it down here
[00:19:50] to emission what emission does it it gives it light so if there's something in front the screen would actually react like real life now we can right click here horizontal split
[00:20:00] let's go in here change it to timeline and if we move the timeline around you'll see that the video is not moving it's moving over here and it's because it's acting like a still frame so we want to zoom in over here
[00:20:10] click on auto refresh and as you can see it should start playing now but it kind of stops playing at around 100 frames thankfully our video does end before 100 frames
[00:20:20] but if your video is longer just increase your frames on here maybe 200 and that will basically you know be the length of that and then from here you can go ahead and have fun animating your phone this video is already
[00:20:30] too long so I can't really make a full in-depth video about this but guess what remember those clean Apple style animations i've got four full episodes breaking down exactly
[00:20:40] how to make them step by step inside of my private community you'll also get access to ton of other exclusive tutorials that will level up your edits fast if you're serious about becoming go at this editing stuff
[00:20:50] hit the first link in the description but with that being said thank you for watching this video and like and subscribe if you want more videos like these
