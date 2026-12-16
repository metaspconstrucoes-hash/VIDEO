# Video 02 — Step 1: Metadata, Description, Settings & Full Transcript

## Metadata
- **Title:** Learn Apple Style Motion Graphics in 20 minutes | After Effects
- **Channel:** Bart_VFX
- **URL:** https://www.youtube.com/watch?v=cpQzSKuEAkM
- **Video ID:** `cpQzSKuEAkM`
- **Duration:** 20:40 (`1240000 ms` / `1239.233 s`)
- **Published:** 2026-03-04T23:18:31Z
- **Views / Likes:** 360,330 / 9,726
- **Chapters:** None listed in YouTube metadata/description.

## Links (Project Files / Assets / Tools)
- Motion Essence Pack: https://editingshift.com/products/motion-essence-pack
- Assets for tutorial (Google Drive): https://drive.google.com/drive/folders/1i5sSYfpjRZC2T-oKJubebnxMcD1fjPWa?usp=sharing

## Full Description
```
[Autopromotion] Motion Essence:

https://editingshift.com/products/motion-essence-pack

Assets for tutorial:
https://drive.google.com/drive/folders/1i5sSYfpjRZC2T-oKJubebnxMcD1fjPWa?usp=sharing
```

## Extracted Plugins, Presets, Shortcuts, Numbers & Settings
- **Composition (`[00:00:30]`):** 1920x1080, **60 fps**, duration **10 seconds**.
- **Background (`[00:00:50]`):** New Solid (`BG`), off-white/light-gray hex code (pasted in UI).
- **Shape Layer (`frame`, `[00:01:30]`):** Rounded Rectangle tool (hold `Shift` for square/circle, increase Roundness), almost-white fill.
- **Shape Layer (`circle`, `[00:02:10]`):** Blue button fill, smaller size.
- **Arrow (`[00:02:40]`–`[00:03:20]`):** Pen tool, Stroke width `6`, Line Cap `Round Cap`, Line Join `Round Join`, Fill off, White color.
- **Expressions (`[00:01:50]`, `[00:04:30]`, `[00:07:50]`):**
  - Bounce expression (pasted on `Size`, `Scale`, `Position`, `Rotation`).
  - Offset expression: `.valueAtTime(time - 0.1)` (`[00:04:30]`).
  - Text Animator 1 (`[00:07:30]`–`[00:08:10]`): Animate `Position` (`Y = -100` or `X = 50` / `X = 100` / `Y = 100`) + `Opacity` (`0%`) + `Expression Selector` (pasted bounce expression), switched between `Words` and `Characters`.
- **Shortcuts:** `U` (Show keyframes), `P` (Position), `S` (Scale), `R` (Rotation), `Alt+Shift+T` (Opacity keyframe), `F9` (Easy Ease), `Ctrl+C` / `Ctrl+V`.
- **Position Values:** Center X = `960` (`[00:09:10]`). Curved motion path via Pen tool bezier handle (`[00:09:50]`).
- **Nulls (`[00:14:40]`, `[00:19:30]`):** `circle controller` null (Shift-parent to snap anchor, then unparent and parent circle to controller) to avoid curved-path drift between stationary keyframes; `all one` master null for global subtle rotation finisher.
- **Motion Blur (`[00:18:50]`):** Enabled on all layers.

## Complete Timestamped Transcript
[00:00:00] is it possible to learn Apple style motion graphics in 20 minutes well yes most people don't realize how simple it is you just need two components expressions and timing and
[00:00:10] if you add 60 frames per second you're going to get that buttery smooth apple style animations so in today's video I'll show you the mechanics behind it we're going to use the technique known as morphing it
[00:00:20] will allow us to go from one shape to another and if you use the right timing and bounce expression it will look premium as and companies might be more interested in your editing so with no more theory
[00:00:30] let's get straight into the practice once you're in After Effects create a new comp set the resolution to 1920x 1080 then for the smooth look change the frame rate to 60 and duration can
[00:00:40] be set to 10 seconds then hit okay so the first step to creating very minimal motion graphics in Apple style is having clean background so for this I'm going to right click go to new
[00:00:50] solid and then here in the color you want to pick that hex code this is going to give you something in between white and gray then we're going to hit okay and let me just rename it to BG
[00:01:00] i'm going to hit okay by the way guys quick interruption i'm cooking an update for my products and this is the last time you can get the threein-one bundle with all the current assets some of them will be gone forever
[00:01:10] for example I'm completely removing version one of Motion Essence and it's not only that but if you get the bundle now you're going to get all the assets plus you're ensuring to get the free future update so make sure to check it out before
[00:01:20] the timer hits zero and it's gone link in the description now back to the show the next step will be creating the shape because we need something to morph so for this I'm going to head over here press and hold and
[00:01:30] I'm going to pick round rectangle tool so if you start creating a shape and you hold shift you're going to be able to create kind of a circle then we're going to recenter and if you don't have a circle you want to make sure to round
[00:01:40] it up over here seems good enough but I'm just going to change the color over here to something almost white let's hit okay and then this is going to be called frame and now
[00:01:50] is the time to apply our expression so for this you want to head over to the comment section below and then grab the first expression I left for you so now with that expression we're going to head over to our frame open it up
[00:02:00] go to contents rectangle one rectangle path one and here we're going to alt click the stopwatch for size now in the expression window you want to paste the expression and then click away
[00:02:10] all right so this is our initial position but we're not going to set up any key frames yet so what I'm going to do is close it down then I'm going to duplicate the layer and we're going to rename it to circle
[00:02:20] so that circle is going to be our blue button in the middle so what I'm going to do is head over to our color and this time I'm going to paste that hex code let's hit okay and then as you can
[00:02:30] notice it's in the exact same size as our frame so for this we're going to decrease the size a little bit and we are kind of aiming for something like that so now in that circle we're going to need
[00:02:40] an arrow so what I'm going to do is make sure this layer is selected then I'm going to grab the pen tool and I'm going to try to roughly create that arrow just like that
[00:02:50] we can't re see anything because we have the stroke turned off so I'm going to click here then click on the solid color hit okay and we're going to turn off fill
[00:03:00] seems pretty good but it's very harsh on the edges so I'm going to head over to the line cap and I'm going to round it up and also in the join all right little adjustment make sure to use
[00:03:10] white color and should be good maybe let's push it a bit towards the left honestly it's going to be very visible because it's going to move very fast so don't worry if it doesn't look perfect so
[00:03:20] now I'm going to go back to our shape one and I'm just going to change the stroke width to six and now we're going to make some order here so I'm going to open it up go to contents and this is going to be called arrow
[00:03:30] and this is going to be called circle so now let's select both of them so if you hold shift and click on another one you're going to be able to do so and then I'm going to click on the stopwatch for
[00:03:40] scale and I'm going to head over to our frame and here in the size we're going to borrow that expression so I'm going to hit Ctrl + C and then in the first scale in the circle
[00:03:50] I'm going to alt click the stopwatch and I'm going to paste that expression so now our goal is to have as few key frames as possible it's just going to be easier to operate so what I'm going to do is delete
[00:04:00] that key frame and I'm going to parent our scale from here to the scale over here in the circle so that way that scale is going to follow what this scale does
[00:04:10] but we kind of want to have it a little bit later than this scale so it's not showing up at the same time but first we need to create the movement because we have only one key frame so I'm going to push it forward
[00:04:20] i'm going to go to the beginning and I'm going to change it to zero so now take a look at that so this is looking pretty cool but the problem is that it's at the same time so what we're going to do to offset our arrow
[00:04:30] a little bit is opening up our expression window here and we're just going to add something to the expression so now you want to add the dot and then we're going to type in value at time like
[00:04:40] that then you're going to pick this over here so I'm going to hit enter and here in the brackets I'm going to type in time minus 0.1 so that way that arrow is
[00:04:50] going to show up a little bit later and whenever you're offsetting some of the assets is just looking way better also if you click on the arrow over here you're going to notice that our anchor point from the arrow is set up over here
[00:05:00] so it's kind of growing from the upper side so what we could do is grab the anchor point tool and put it in the middle
[00:05:10] now I'm going to close down everything then I'm going to hit U again and I'm going to open up our frame so here what we want to do is set up a key frame for size so I'm going to do so
[00:05:20] then I'm going to go back and we're going to set it up to zero all right so it's showing up a little bit too late so we're going to squeeze it in and here again we can just change
[00:05:30] the timing a little bit so now the goal is to find the right timing to start another movement so now we're going to create the first morphing technique which is
[00:05:40] going to expand our circle so what I'm going to do is push that button over here that circle to the right and automatically the rectangle our frame is going to grow so the way we do
[00:05:50] it is first create a key frame for positioning our circle so I'm going to hit P create a key frame then here in the size we're going to set up another key frame over here and
[00:06:00] now if this is going to the right then this is going to automatically expand but what we need to do is uncheck constraint proportions so now I'm just going to expand it like that and let's
[00:06:10] take a look okay looking pretty cool but as you can notice this is having that bouncy effect but our button doesn't so what I'm going to do is open up size then copy
[00:06:20] the expression and we're going to alt click the stopwatch for position now let's paste it here and we're going to have something like that so this is looking pretty awesome but I feel like it's a bit too slow so I'm
[00:06:30] going to squeeze in these two key frames and then again we can just play around with the timing so let's say we're going to take this key frame and have it one frame forward
[00:06:40] so as you can notice on the side it's just going to be a little bit different and it's just always looking a little bit better it's kind of looking like the button is actually pushing that rectangle all right so our animation
[00:06:50] is looking pretty cool so far but I feel like it's a bit too late so I'm going to squeeze it in like that and the timing should be a bit better or maybe let's put it over here all right
[00:07:00] so now is the time for our text so whenever the button is pushing the rectangle we're going to drop our text over here in the frame so I'm going to grab the type tool and here I'm going to type in iPhone
[00:07:10] 17 Pro you can't really see anything because it's white so we're going to change the color to something like that let's hit okay all right so that text also needs to be introduced with an expression
[00:07:20] so what I'm going to do is trim it over here then let's hit U and we can actually push these key frames a little bit backwards again and then I'm going to head over here to our
[00:07:30] properties i'm going to go to animate position and here we're going to need to drop it from the top so in order to do so we need to change the Y value so I'm
[00:07:40] going to set it to - 100 we're just going to put it over here and then we're going to also need to add opacity so I'm going to head over here to add property and let's find opacity
[00:07:50] then change it to 0% so it's going to reveal and then is the time for another expression which is the second one in the comment so you want to head over to add then we're going to go over to the
[00:08:00] selector expression and here if you open it up and go over to the amount we got the window to paste our expression so let's go ahead and do that and now as you can notice
[00:08:10] our text is dropping with characters but we want to make it based on words so make sure to go over here and change it to words and that way we're going to have something like that our next step would be morphing
[00:08:20] it again into more extended view so what I'm going to do is make sure to go over to the circle then I'm going to hit U i'm gonna set a key frame for position over here then I'm going to move forward
[00:08:30] and we kind of want to put that circle somewhere here because it's gonna turn into a longer button so what I'm going to do is go down then to the left with X
[00:08:40] and we're going to have something like that all right looks pretty cool but we also need to expand our size in our circle so what I'm going to do is make sure to select this layer then head over to our circle
[00:08:50] and now in the size I'm going to create a key frame that is starting together with this one and then we're going to move over to the second key frame we're going to uncheck constraint proportions
[00:09:00] and we're going to expand X just something like that probably maybe more then we can also adjust X over here
[00:09:10] actually if you set up the X over here to 960 we're going to have it exactly in the middle so we got our circle going downwards and then we need to expand our frame so for this I'm going to
[00:09:20] open up our key frames in frame then I'm going to set a key frame for size move forward and we're going to expand Y okay let's take a look okay looking pretty cool
[00:09:30] okay let's make some adjustments here so we're going to expand the size in the circle also we could squeeze it in a little bit in Y and we can go downwards with position all right but
[00:09:40] the problem is that it's going in a linear way and I don't really like how it looks so what I'm going to do is make sure the position is selected and then if you grab the pen tool you're going to be able
[00:09:50] to grab the point for position just like that let's make sure to adjust it over here we don't want to go overboard
[00:10:00] and let's see what we got all right it's way better because it's kind of turning instead of going in a linear way so we're going to leave it like that and then what we're going to do is duplicate our text
[00:10:10] over here for the iPhone 17 Pro then in the first text I'm going to apply the key frame for opacity i'm going to move forward and I'm going to change it to 0% so that
[00:10:20] way it's going to disappear at this movement and then we're going to introduce another text which is going to be actually the exact same one but we're going to put it in the right upper corner and
[00:10:30] we're going to need to mess around with the settings so let's go over to the text animator one and here we kind of want to slide it in from the middle so what I'm going to do is change the
[00:10:40] value over here to positive one and then in the X we need to go to the left so I'm going to set it to 50 so let's see right it's looking pretty cool but it's
[00:10:50] in the wrong position so we're going to place it somewhere here then we're going to need one more text over here so what I'm going to do is duplicate it
[00:11:00] then I'm going to go over to this one i'm going to drop it a little bit lower and this is going to be our price so here we're going to type in 199
[00:11:10] and also we're going to change the font to something thinner maybe regular yeah it should be good so we're going to leave it like that and then we're going to mess around with the settings over here as well
[00:11:20] so this time I want to introduce it from the right so let me just change the value over here to let's say 100 and then we want to leave Y untouched so I'm going to set it
[00:11:30] to zero and here in the expression selector we're going to change based on words to characters this time so let's take a look then let me just close
[00:11:40] it down again and we're going to duplicate our iPhone 17 Pro one more time so this time this layer is going to be set somewhere here and we're going to rename it to pay
[00:11:50] okay let me just put it in the middle over here and now in that text we're going to change the settings again so I'm going to go to text animator one i'm going to change X to zero
[00:12:00] and this value is going to be set to -00 so it's going to go from the top but now we have a little bit of a problem because our pay text
[00:12:10] is not really following our button over here so what I'm going to do is make sure to take par and link and we're going to use the pick whip and attach it to our circle so
[00:12:20] that way it's going to be connected plus it's going to have its own expression which is going to look pretty sick but there are a few adjustments we need to apply first of all it needs to be a little bit lower and then whenever
[00:12:30] this is happening we want to change the color of the button of our circle so what I'm going to do is head over to the circle then let's hit U i'm going to have the time indicator on these first key
[00:12:40] frames i'm going to create a key frame for fill color and here at this very moment on the second key frames we're going to apply that hex code so let's hit okay so that way it's
[00:12:50] going to turn into something like that which is looking pretty sick already but we need to remove the arrow from behind the text so what I'm going to do is click on this layer go over here to the first key frames let's
[00:13:00] click on the arrow and here I'm going to click on the opacity let's move over here we're going to change it to zero and let's see how it looks okay pretty cool let's maybe
[00:13:10] put it somewhere here and maybe let's start that text a little bit earlier okay I think it's better all right so we got already a pretty cool animation and the next step will be adding
[00:13:20] our asset so I'm going to drop it over here and we need to adjust the scale and also the position so I think somewhere here should be fine and now we need to just find the
[00:13:30] expression so I'm going to head over to the size i'm going to copy the expression then we're going to close it down and I'm going to hit P for our iPhone now I'm going to alt click the stopwatch paste the
[00:13:40] expression and we're going to be able to set up the key frames so let's place one over here then go to the beginning and we're going to drop it a little bit lower
[00:13:50] i'm thinking about making the movement a little bit more subtle so I'm going to probably have it like that yeah it's better I guess and now as you can notice this movement that over here is kind of
[00:14:00] starting out of the blue so what we need to do is activate it somehow so for this I'm going to head over to the circle which is this button and I'm going to hit S then I'm going to create a key frame for scale
[00:14:10] move forward and I'm going to push it in by decreasing the value all right then we're going to copy the first key frame paste it over here and that way we're going to have that button press
[00:14:20] but it's a bit too late so let's adjust it okay looking pretty cool but I'm just going to expand the key frames and then I'm going to hit F9 so it's smooth okay okay you
[00:14:30] need to find the sweet spot all right I think this is going to be perfect now we're going to morph everything into the last segment where there's only an iPhone the text and one of the frames so around this
[00:14:40] time where the movement stops we're going to need to apply one null object so what I'm going to do is right click go to new no object let's place it right above
[00:14:50] our circle and I'm going to rename it to circle controller so now we want to snap that anchor point to the middle of the circle so what I'm going to do is select the circle
[00:15:00] controller then hold shift and parent it to the circle so now as you can notice it's snapped so we're going to disable it and then instead we're going to use the pig
[00:15:10] whip and parent it to the circle controller okay now I'm going to hit P for this layer i'm going to open it up copy our expression again go to the position
[00:15:20] in our circle actually circle controller i'm going to alt click the stopwatch paste it here and we should be good and the reason we needed to use the no object is because if we
[00:15:30] started to play around with the key frames over here it would mess up the whole thing check it out so if I place a key frame over here and I start going upwards it's going to look cool but in the middle
[00:15:40] of these key frames where it should be stationary it's going to start moving so this is a big problem so we don't want that so we're going to delete it and with the help of the new object
[00:15:50] we're going to be able to fix it and it only happens whenever you add the curved movement so keep it in mind so now what I'm going to do is set up some key frames probably at this moment whenever
[00:16:00] everything stops so let's close down everything for now and we're going to start with the frame so I'm going to hit you over here i'm going to place a key frame for size then I'm also going to place a key frame
[00:16:10] for opacity then we're going to head over to the circle and here we're going to need a key frame for our color and then also the size now we can move on here in the circle controller
[00:16:20] we're going to need the key frame for position so let's go ahead and create one then that text is not really necessary anymore it's disappeared over here so we can trim it to this position
[00:16:30] then in terms of these three texts we're going to use opacity key frames so I'm going to hold alt shift t and that way three key frames are going to pop up now in terms of our iPhone I'm going
[00:16:40] to apply scale key frame and also the position key frame now I'm going to open up position copy our expression let's close it down and I'm going to alt click the stopwatch
[00:16:50] for the scale let's paste it here and I think we're ready we're ready to turn it into the last segment so now move couple of frames forward so let me just pull it up a little bit and we're going to
[00:17:00] go from the bottom so here I'm going to set the opacity to zero we're going to squeeze in Y just like that then in terms of the color we're going to copy the first color from here
[00:17:10] i'm going to paste it so it turns into blue and then we're going to need to expand Y in the size for the circle and we're going to squeeze it in a little bit in the X
[00:17:20] then we need to make sure to go over to the middle so I'm going to open up action safe and I'm going to drag our position in the circle circle controller i mean let's put it like that then in
[00:17:30] terms of these three texts we're going to change it to 0% and our iPhone needs to get smaller and we're going to place him somewhere on the left okay so let's see what we got
[00:17:40] okay pretty cool now what I'm going to do is create another text so what you want to do is duplicate pay then hit you we're going to have the time indicator over here then I'm going to
[00:17:50] delete the key frames for opacity and I'm going to place it on top now you want to start that layer around this time whenever we got the movement and we're going to change the color to fully white
[00:18:00] let's hit okay and here we're going to change the name to track order okay let's have it somewhere in the middle okay so this is pretty cool but I feel like these words could go from
[00:18:10] the bottom so what I'm going to do is open up text go to animator one and I'm going to change the value over here to 100 let's see okay a little bit better then
[00:18:20] I'm going to push it backwards and then also I'm going to head over to the circle controller and I'm going to expand that key frame yeah it might be a little bit better to be honest
[00:18:30] actually this is looking pretty cool yeah I'm going to leave it like that then we also need to push in the button for the pressing movement so I'm going to copy these key frames in the circle then paste them
[00:18:40] and it needs to happen right before the movement starts and then here in the scale I'm just going to mess around with this like I told you before sometimes offsetting the timing
[00:18:50] is causing the animation to look better yeah I think this might be it now let me just turn on the motion blur and we're going to disable the action save and let's see
[00:19:02] all right the whole animation looks sick but I'm thinking about slowing down the movement over here maybe let's take these key
[00:19:10] frames apart from this one and just push it a bit to the right then also this one yeah this is sick
[00:19:20] maybe just to smooth it out a bit I'm going to apply opacity key frames to the iPhone yeah it's a bit better in terms of a finisher for this whole animation I'm going to give you
[00:19:30] a pro tip so whenever you just create a no object then let's call it all one and then just attach everything that is not parented already apart from the background to our
[00:19:40] all one layer then we're going to be able to add a little bit of rotation for the whole thing but first we're going to need an expression so I'm going to borrow it from a random place then I'm going to hit R
[00:19:50] alt click the stopwatch paste the expression create a key frame move forward and we're just going to slightly increase degrees then we're going to copy
[00:20:00] the first key frame paste it here and let's see okay now the timing is off all right this is actually fire so just adding a slight
[00:20:10] rotation is always kind of stitching it all together we could just see how it would look if we placed it here so I'm going to copy this then let's say we're going to paste it here and then in the middle key
[00:20:20] frame I'm just going to change the rotation to a negative value okay might be actually better to be honest all right guys i think we got it it turned out absolutely fantastic
[00:20:30] it's always a lot of fun playing around with morphing shapes but yeah hopefully you found it valuable make sure to check out the video on the screen and I will see you in the next one cheers guys
