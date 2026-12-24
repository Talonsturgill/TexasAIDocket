import re,sys
F={
1:("Feel curiosity at a phone doing a lab's work. Know Texas A&M vets trained an AI on smartphone photos taken through a microscope.",
 "Top third, the kicker and hook on the cobalt sweep at left. Middle third, the dek at left and the phone on the eyepiece at right. Bottom third, the second phone on the bench and the microscope stage with its contact shadow.",
 "The lit phone screen on the eyepiece, violet cells with the large ones boxed in gold",
 "A real microscope with a phone clipped on makes the claim physical before it is read, so a spatial scene carries the cover."),
2:("Feel that this is a real dog's sample. Know the slides are lymph node aspirates from dogs.",
 "Top third, the gloved fingertip and the frosted end of the slide. Middle third, the violet smear and the needle bead. Bottom third, the hook and dek seated low left on the cerulean pad.",
 "The violet-to-rose smear on the glass, lit along its feathered edge",
 "A macro of the glass and the gloved hand shows the sample as a held object, which a flat drawing can't do."),
3:("Feel that the AI's view can be seen. Know the tool measures the share of small versus intermediate-to-large lymphocytes.",
 "Top two thirds, the field of domed cells on lilac glass with raised boxes and the two pills. Bottom third, the hook and dek on the violet wash.",
 "The gold-railed boxes on the intermediate-to-large lymphocytes",
 "Cells built in depth at cell scale, each in a raised box, show what the detector marks as objects with height and shadow."),
4:("Feel slow, careful human work. Know a pathologist in an uncertain case may count a few hundred cells by hand.",
 "Top third, the kicker and the monitor of cells. Middle third, the hook and dek at left and the microscope at right. Bottom third, the hand on the chrome tally counter and the pen on the bench.",
 "The pathologist's hand on the chrome tally counter",
 "An interior at the bench puts a person's hand on the count, so the scale of hand work reads as labour."),
5:("Feel scale. Know the team annotated the cells across the study's images.",
 "Top third, the hook and dek at right on the peach sky. Middle third, the ream tower rising past the scientist. Bottom third, the scientist's feet, the phone at the tower's base and the studio floor.",
 "The ream tower, one sheet per annotated cell, beside the standing scientist",
 "A pile measured sheet by sheet against a standing person turns the count into a height a reader can compare."),
6:("Feel that these were real patients. Know the images came from aspirates without lymphoma and aspirates with one type of lymphoma.",
 "Top third, the kicker, hook and dek at left on the cobalt bench. Middle third, the Lymphoma pill and the long rack of slides. Bottom third, the short rack with its No lymphoma pill and the tray edge.",
 "The two slide racks at one pitch, read as two lengths",
 "Slides set at one pitch from one start line make the two counts readable as lengths, which a relief of real glass carries."),
7:("Feel honest precision. Know every test aspirate was called correctly while single cells still slipped.",
 "Top third, the kicker, hook and dek on the violet field. Middle third, the aspirate slide under the lens with its tick. Bottom third, the stage micrometer with the two filled tracks.",
 "The two railed tracks on the stage micrometer, filled by cyan rods",
 "Tracks engraved on a real stage micrometer let the two cell-level scores read as filled lengths on lab glass."),
8:("Feel the honest limit. Know the study covers one type of lymphoma from one place, and Dr. Chu says it doesn't show every form.",
 "Top third, the kicker and hook at right over the cabinet bank. Middle third, the dek at right and the receding drawers at left. Bottom third, the one open drawer and its tray of identical smears.",
 "The one open drawer, its tray of slides all carrying the same smear",
 "A bank of shut cabinets with one drawer open shows how narrow the sample is as a physical archive."),
9:("Feel what comes next. Know clinical use would need samples from more institutions and a broader range of diseases.",
 "Top third, the kicker, hook and dek at left with the idle microscope at right. Middle third, the dek's end and the lit bench. Bottom third, the full slide box beside the open empty box.",
 "The open milky slide box with its bare slots, beside the full one",
 "Two real boxes on a bench, one full and one empty, make the missing samples a visible absence."),
}
for p in sys.argv[1:]:
    s=open(p).read()
    parts=re.split(r'(?m)(?=^slide: \d+$)',s)
    out=[]
    for part in parts:
        m=re.match(r'slide: (\d+)\n',part)
        if m and int(m.group(1)) in F and "\njob:" not in part:
            job,bands,focal,why=F[int(m.group(1))]
            part=part.replace("\nnumerals:","\njob: "+job+"\nnumerals:",1) if "\nnumerals:" in part.split("```")[0] else part.replace("\ncomposition:","\njob: "+job+"\ncomposition:",1)
            part=re.sub(r'(\ncomposition:\n  structure: [^\n]*\n)',lambda mm: mm.group(1)+"  bands: "+bands+"\n  focal: "+focal+"\n",part,1)
            part=re.sub(r'(\nart:\n  technique: [^\n]*\n)',lambda mm: mm.group(1)+"  why_this_technique: "+why+"\n",part,1)
        out.append(part)
    open(p,'w').write("".join(out))
