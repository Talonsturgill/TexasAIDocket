# notes, slide 09 (Your turn, "Tell the state by February 1st")

Concept (concepts file pick 1): dented galvanized rural mailbox on a cedar post big at right, red flag up, door dropped
open hanging, envelope poking out of the mouth; a fence of exactly FIG.window_days (31) cedar posts from the left edge
running away beside a caliche road, bending right up a green rise; small ambulance (chassis K.make('ambulance', {lights:true}))
cresting past the last post with flashing rear lamps. Why: the reader's act (flag up, letter in) is the hero, the window walked
out as posts to a far point; wide low exterior unlike frame 8's macro tabletop.

Camera: eye 0.85 m on the road, FOV 40, level toward -z. Key az -40 el 26 (sun behind left shoulder), v2explainer world
copy (clouds 0.2, fog 0.0019). deckRig via CH.rigSpec(W, 48, 4096), target [-1.5,0,-20].
Type: top left in the sky, hook left 80 top 150 width 620 (fit max 98, 2 lines), dek follows width 540. CH.seat a 0.56.

Built in the slide: own terrain mesh (hAt: rise to 7 m by 125 m, far hills), road ribbon following the fence offset 2.6 m,
cedar posts (noise-displaced twisted cylinders), 4 wire tubes, mailbox from an ExtrudeGeometry shell with dents, rolled
seams, rust seam tubes, dark violet recessed plug for the inside, hanging door (rotation.x 2.75), envelope, red flag.
Kit: ambulance (chassis), pasture bluebonnet x2, live_oak x2, mesquite x3, TXT.scatter grass/rock.
Checks: post count == FIG.window_days (throws), every post in frame and not overlapping its neighbour (throws), mailbox >= 1/3
frame height (throws). Acts: flag swing, door swing, ambulance drive, rear lamp glow blink, lamp lens blink.

Renders:
1. first build: door stuck out edge-on like a rod, interior peach, giant foreground grass, road too white, box cropped.
2. door hanging, liner plug, smaller grass, warmer road: ambulance hidden behind the door; plug poked through a dent.
3. yaw -0.6 so mouth faces camera, envelope visible, mesquites: ambulance still half behind the door edge.
4. fence end moved left (8,-125), ambulance moved to just past the last post; bigger flag; pebbles on the road.
5. pebbles shrunk (the first pass read as marshmallow blobs), weedy crown strip of grass between the tracks, deeper ruts.
6. warmer caliche (#e6c88e), lighter foot wash (a 0.36), warmer cedar, low frequency colour mottle on the rise. Stopped at six.

Gates on render 6: qa WARN, fails 0, warns 2 (the SKY IN FRAME verdict line; dek worst point contrast 4.5, box mean 5.3).
value_register ok (grey mid 0.146, vivid 0.487, near black 0.001). Motion probe ok, changed_share 0.0093, not weak.
Self score 7.5. Still weak: the bottom third is a pale road with not much in it (soft, lavender under the foot wash);
the green rise behind the fence is a smooth gradient; the cedar posts lean lavender-grey; the foreground grass tufts are low poly.
Next I'd try: pitch the camera up about 2 degrees and push the mailbox back to about 3.8 m so the road gives up some
frame to sky (check the post foot stays clear of the site line), add a pole shadow across the road, and put texture on the rise.
