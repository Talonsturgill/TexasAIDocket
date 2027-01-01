# Slide 05, round 2 rework (r1 critique 6.0, flow 7.0)

Findings fixed: orange tab read as tab 1 (top, far, small) -> now tab 31 is the LAST, LOWEST, NEAREST and LARGEST.
Backup of the r1 slide: work/render-05b/slide-05.r1.html.bak. Render dir work/render-05b.

What changed in out/2026-12-31/slides/slide-05.html
- tabY reversed: tab 1 at the head of the back section, each next tab one pitch lower and one section nearer; the last
  (FIG.list_items) at the tail of the front section. The last tab is cut LAST_BIG=3.4 pitches tall, LAST_OUT=2.4x prouder,
  2.2x thicker (emphasis; the count stays 31).
- Packet mirrored (scale.x = -1, page maps flipped back) so the front page is on the right and the stair reads left to
  right, far and high to near and low. Camera placed in packet-local terms (CAM_L [0.64, 0.77] fore/front bearing,
  D_CAM 0.74 from the tail corner, H_CAM 0.15 above the desk), fov 44, and CH.aim pins the ORANGE TAB to (730, 1060).
- Leaves fan about the bound spine (FANY +/-7 deg at the fore edge, back swing back, front swing forward) plus 0.8 deg
  head lean, so sections separate at the tab edge.
- Orange material: MeshStandard, color+emissive #FF5A1F, emissiveIntensity 0.72, toneMapped false, envMap 0.05,
  txSurface false. Measured in my own PIL pass at 216x270: 0.0042 of the frame within 12 Lab units of #FF5A1F.
- Key moved to az -30 el 50 (upper left) so tab casts fall short and right instead of a moire across the fore edge;
  shadow normalBias 0.005, radius 4. Wall raised to 14 m (no ceiling edge in frame).
- Type: hook top 150 width 800, fit 66 to 80, 2 lines; dek width 380 left column beside the stair.
Checks in code: FIG keys exactly list_items; tabs built == NT; exactly one accent tab and it is k == NT; tabY strictly
falls k to k+1; the last tab nearest the camera of all 31; its proud face's screen area > 2.5x tab 1's and > 0.0025
of the frame; it stays above y 1150 (clear of the footer wash); every tab inside the frame and clear of the hook and
dek rects (each countable); each next tab sits lower on screen.
Kept: const TXT = init(THREE), TXT.frame, TXT.ground, TXT.add, TXT.snapshot, the three fn actors. Chassis untouched.

Renders (render-05b): 0 baseline of r1; 1 too close (fills frame, vivid 0.175 refused); 2 fov 34 even bigger;
3 D 0.78: right direction, orange too small, dek struck by packet edge (qa fail); 4 wide lens, orange in footer wash,
ceiling edge through dek; 5 aimed by the orange tab, tabs 1 to 6 under the headline; 6 frontal bearing, rect clearance
check, narrow dek: qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (grey mid 0.202, vivid 0.468,
near black 0.002). Motion probe ok, changed share 0.0839, no unrigged or weak actors.

Self score 7.5. Still weak:
- the front page is cropped at the right frame edge and the ambulance is hidden behind the packet; the bay reads only
  as a blue ribbed wall with a butter door head and a sliver of sky (flow's "station" note not met).
- the lower left is a flat blue wall over a soft, blurred desk top.
- headline breaks "put / it in writing" at the fit size.
Next: AIM_X ~680 with dek width 360 to uncrop the page; move the door opening left of the packet (DX0 ~ -4) with the
ambulance nose-on in it, so the lower left becomes the sunlit bay.
