# Verify a built artifact before claiming it works

## Verify in the conditions the user will use

- Test the artifact cold, with no prior click or playback in that session, on the device and network the user will actually use.

- Test both the phone and the computer web view when the user will use both, and test on the VPN node the user currently uses.

- Treat a probe that clicked play first as a probe of the play button, not as proof that the artifact plays on open.

- Keep the previous version live until the new version passes the cold test, and say which version you tested.

## Check that video actually moves

- Confirm the play control is enabled and clickable, the duration reads as a number, and the picture changes between the start and a few seconds in.

- Confirm the sound the user expects is present or absent as designed, and name which track you heard.

- Check the delivered file before you publish it, and read its duration, file size and whether its metadata sits at the head of the file for streaming.

- Offer a smaller web encoded copy when the master file will not load on the phone, and test that copy the same cold way.

## Reconcile counts against the source files

- Count the source files on disk before you report progress, and compare that count with the count the board displays.

- Sync the board in the same step as the work that changes it, and recheck the displayed totals after the sync.

- List every item that is still unreviewed or still to redo, and do not report a total as complete while any item remains in that list.

## Report only what you observed

- Report the device, the network, the version stamp and the exact frame or time you saw, and keep that report separate from what the code intends to do.

- Say that a fix is untested when you have not repeated the cold test after the change, and do not call it fixed.

- When the user reports the same failure again, start from their report and retest from cold, and do not repeat the previous explanation as the answer.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Give the user a direct file download alongside the in page player, so a player failure still leaves them a way to watch the work.

- Split a long rough cut into its short source packs when the long file will not stream, and let the user watch the packs while you fix the long file.
