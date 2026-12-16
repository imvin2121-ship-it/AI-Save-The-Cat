# Produce AI video shots and chained long takes

## Plan the shot list before spending generation

- Decide the form first. A cut sequence is planned as single shots below, and a continuous long take is planned as one camera move in the next section.

- For a cut sequence, break the piece into single shots before you generate anything, and give each shot one action, one location and one story beat.

- Write the intended duration, the people in frame and the camera behaviour for every shot, and keep that list beside the storyboard.

- In a cut sequence, route repeatable travel, weather, parallax and beat timed movement to code animation first, and reserve video generation for performance, emotion, dance and hand acting.

- Budget the available generation quota across the shot list before you start, and hold some back for redos instead of spending it all on first attempts.

- Give memory or flashback shots a visibly different situation, age, wardrobe and grade from present day shots, so the story reads without explanation.

- Open a new scene with a wide shot that establishes the space and the distance between people before you generate closer coverage.

- Archive the exact prompt and reference images sent for every shot or segment beside its file, so a later fault can be traced to what was actually sent.

## Plan a continuous long take as one camera move

- Treat a no-cut long take built from short generated segments as a chaining problem, not a shot list, and plan the whole route before you generate any segment.

- Map every segment to its place on the route with start and end time, what the camera passes, where it dwells and where it speeds up in transit, and how the light changes across the whole piece rather than holding one grade throughout.

- Write one shared prompt prefix for the whole piece covering style, pixel or render standard, palette, light arc and the single continuous camera, and reuse it unchanged on every segment.

- Describe the camera concretely for each segment, with direction, height, speed and how the speed changes, turns, rises, falls and what it approaches or leaves. Never rely on a slogan such as never stop the camera, because the model cannot act on a phrase that does not say how the camera moves.

- Keep one gentle trajectory across segment boundaries. Continue in the same direction with at most a small turn or a slow rise or downward press, and never pull wide back and then push in fast at a sharp reverse angle, because that reversal breaks the long take even when each segment looks fine alone. The push into and pull out of a full frame occlusion below is the one deliberate exception, and it happens inside the occluder rather than across open scene.

- Do not widen a segment or force its tail frame onto a landmark hero frame just to make a join. A landmark glimpsed in passing along the route can be enough, and the route and trajectory decide where a segment ends.

- Write the geography as hard constraints before generating, including which side of the frame fixed landmarks, water, roads and buildings sit on and which side of them the camera travels, so a segment cannot quietly put the camera on the wrong bank or street.

- Research period or place specific forms, colours, clothing, vehicles and signage from reference material before generating, and check generated stills against those references instead of trusting the model to know the period.

- Supply a reference image for every scene, character and important prop that appears, and label what each reference locks. Do not blame the model for inventing a modern building or wrong costume it was never shown.

- Keep modern trigger words out of period prompts when the word itself invites modern forms, and name the period forms you want instead.

- Design segment boundaries so the generated duration is used. Do not generate a long segment planning to discard half of it without saying what that waste costs in quota and getting agreement first.

- Think the plan through and check it twice against route, geography, light and joins before spending generation, and test one join before batching the rest of the chain.

## Lock identity and camera in the prompt

- Start from the approved character sheet or locked face for every recurring character, and label that image in the prompt as the identity and costume reference rather than the pose to copy.

- Restate the invariants on every generation, including age, face, hairstyle, costume, palette and the exact number of people in frame.

- State the emotion as a positive direction such as relaxed or quietly hopeful, and name the emotions to avoid when earlier shots drifted too sad, too old or too weathered.

- For a locked shot, describe it as a living still photograph or cinemagraph with an identical first and last frame, and state that any camera move, push in or zoom fails the shot.

- Name the only motion allowed inside the frame, such as hair, cloth, water, light or a small gesture, and keep everything else still.

- Treat that locked wording as the default for locked shots because it held the camera on five of five shots in one redo wave, and write an explicit camera path instead when the shot truly needs movement.

- Ask for one shot or one continuous segment at a time at the exact duration the edit needs, and do not ask one generation to cover several cuts.

## Chain segments so the join does not show

- When exact frame chaining is the chosen method, define each join by one approved frame that must actually appear in the finished piece, with the earlier segment ending on that frame and the next segment starting from it. A similar composition does not meet that standard, and choosing occlusion instead is a different method with its own full frame test below.

- Do not trust a prompt instruction or a tail reference image to make frontal generation land exactly on a chosen final frame. In this workflow that failed repeatedly, with the approved frame never appearing and the geography drifting, so change method instead of re-rolling the same setup.

- Generate the next segment from the actual extracted tail frame of the previous segment, not from the same source image handed to both segments. Two segments given one image each redraw it, so the join becomes two similar redraws with mismatched detail.

- When the join frame is fixed before the earlier segment exists, generate that earlier segment backwards from the join frame, describing the camera retreating along the route, then reverse the clip so it plays forward and ends on the join frame. Then generate the next segment from the actual tail frame of the reversed clip.

- Treat reverse generation as a tested workaround, not a guarantee. Check reversed motion for anything that reads wrong backwards, such as people, water, smoke, falling objects or readable text.

- Keep the camera moving through an exact frame join at a matched speed, trajectory and angle. A segment that slows, freezes for its last seconds and then jumps reads as a cut, however good each segment looks alone.

- Judge a chain by the joined pair, never by one segment alone, and do not present a single good segment as proof the long take works.

- Use an occlusion transition only when exact frame chaining is not the chosen method, and plan it around an occluder already in the scene, such as cloth, a sail, a wall or a passing vehicle. Push into that occluder until it fills the whole frame, cut to a matching full frame occluder in the next segment, then pull out into the new view.

- Call a join an occlusion only when the occluder covers the frame edge to edge on both sides of the cut. If any of the old or new scene still shows around it, or the join frames show both scenes at once, it is a dissolve with ghosting and not an occlusion, however it was intended.

- Re-cut an occlusion from existing material before regenerating anything. An edit that pushes into existing cloth until it is full frame and pulls out of the next full frame cloth costs no generation, and its residuals are the texture change and any detail that appears at the cut, which you state plainly instead of calling it a seamless long take.

## Inspect every shot before it enters the edit

- Sample frames from the start, middle and end of each generated shot and read them before you report the shot done.

- Compare the subject scale across those frames to catch a hidden push in, and reject the shot when the framing grows.

- Count the people in each sampled frame, and reject the shot when anyone is duplicated, merged or missing.

- Check face, age, costume and emotion against the locked reference, and check hands and props where the shot draws attention to them.

- Read the delivered file duration and resolution, and trim any reference sheet or slate frames from the head before assembly.

- For a chained long take, inspect the last frames of one segment and the first frames of the next frame by frame, and compare the join frames side by side for exact frame presence where that method was chosen, geography, period forms and modern intrusions.

- Measure or eyeball camera speed and direction across the join, and reject a join with a freeze, a speed jump, a sharp trajectory reversal or a pull back followed by a fast push in, even when both segments pass on their own.

- For an occlusion join, extract the frames either side of the cut and check each one for full frame coverage with no scene visible at any edge and no ghost of the other scene. Describe the join from those checked frames, never from what the prompt or edit was meant to do.

- State any residual join fault, such as a short transition or ghosting in stills, before the user finds it, and never call a join seamless before that frame check.

- Change one variable per redo, such as the camera wording or the emotion direction, and keep the version that passes beside the failed one so the difference stays visible.

- Keep a pass and redo list per shot, and do not call the sequence complete while any shot remains on the redo list.

## Assemble without faking the length

- Cut to the full intended duration with enough shots, holds and loops, and label anything shorter as a preview rather than the finished piece.

- Never stretch a short cut to full length to make the runtime match, because stretched motion reads as a low frame rate and the user will see the judder.

- Label interpolated or retimed material as such when you deliver it, and keep the untouched generated originals available for the final edit.

- Deliver edited versions from the original resolution material, and keep any smaller preview copy clearly labelled as a preview.

- Verify the assembled file and any review board with a built-artifact verification pass before you claim either one plays.



## Alternatives for better results

- Use [Pixel Code Animation](../pixel-code-animation/SKILL.md) for walking, driving, parallax and weather shots, so video quota goes only to shots that need a performance.
