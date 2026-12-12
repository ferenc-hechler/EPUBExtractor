# Example run

```
OLLAMA_URL: http://localhost:11434
EMBED_MODEL: nomic-embed-text
CHAT_MODEL: qwen4:latest
INPUT_FOLDER: ../output/EPUBs
DEFAULT_QUESTION: What is the name of the ship?
Usage: python ask_epub.py "<your question>"
Loading accessible_epub_3-rag.json...
Loading childrens-literature-rag.json...
Loading moby-dick-rag.json...
---
You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the documents I have."
Do not use outside knowledge and do not make anything up.

CONTEXT:

[From moby-dick.txt at character 871391]

``` 
the cabin, Stubb now called his boat’s crew, and pulled off for the stranger. Drawing across her bow, he perceived that in accordance with the fanciful French taste, the upper part of her stem-piece was carved in the likeness of a huge drooping stalk, was painted green, and for thorns had copper spikes projecting from it here and there; the whole terminating in a symmetrical folded bulb of a bright red colour. Upon her head boards, in large gilt letters, he read “Bouton de Rose,”—Rose-button, or Rose-bud; and this was the romantic name of this aromatic ship.
Though Stubb did not understand the BOUTON part of the inscription, yet the word ROSE, and the bulbous figure-head put together, sufficiently explained the whole to him.
“A wooden rose-bud, eh?” he cried with his hand to his nose, “that will do very well; but how like all creation it smells!”
Now in order to hold direct communication with the people on deck, he had to pull round the bows to the starboard side, and thus come close to the blasted whale; and so talk over it.
Arrived then at this spot, with one hand still to his nose, he bawled—"Bouton-de-Rose, ahoy! are there any of you Bouton-de-Roses that speak English?”
“Yes,” rejoined a Guernsey-man from the bulwarks, who turned out to be the chief-mate.
“Well, then, my Bouton-de-Rose-bud, have you seen the White Whale?”
“WHAT whale?”
“The WHITE Whale—a Sperm Whale—Moby Dick, have ye seen him?
“Never heard of such a whale. Cachalot Blanche! White Whale—no.”
“Very good, then; good bye now, and I’ll call again in a minute.”
Then rapidly pulling back towards the Pequod, and seeing Ahab leaning over the quarter-deck rail awaiting his report, he moulded his two hands into a trumpet and shouted—"No, Sir! No!” Upon which Ahab retired, and Stubb returned to the Frenchman.
He now perceived that the Guernsey-man, who had just got into the chains, and was using a cutting-spade, had slung his nose in a sort of bag.
“What’s the matter with your nose, there?” said Stubb. “Broke it?”
“I wish it was broken, or that I didn’t have any nose at all!” answered the Guernsey-man, wh
``` 

[From moby-dick.txt at character 1123506]

``` 
r old age too—Yes, yes, you relent; I see it—run, run, men, now, and stand by to square in the yards.”
“Avast,” cried Ahab—"touch not a rope-yarn"; then in a voice that prolongingly moulded every word—"Captain Gardiner, I will not do it. Even now I lose time. Good-bye, good-bye. God bless ye, man, and may I forgive myself, but I must go. Mr. Starbuck, look at the binnacle watch, and in three minutes from this present instant warn off all strangers: then brace forward again, and let the ship sail as before.”
Hurriedly turning, with averted face, he descended into his cabin, leaving the strange captain transfixed at this unconditional and utter rejection of his so earnest suit. But starting from his enchantment, Gardiner silently hurried to the side; more fell than stepped into his boat, and returned to his ship.
Soon the two ships diverged their wakes; and long as the strange vessel was in view, she was seen to yaw hither and thither at every dark spot, however small, on the sea. This way and that her yards were swung round; starboard and larboard, she continued to tack; now she beat against a head sea; and again it pushed her before it; while all the while, her masts and yards were thickly clustered with men, as three tall cherry trees, when the boys are cherrying among the boughs.
But by her still halting course and winding, woeful way, you plainly saw that this ship that so wept with spray, still remained without comfort. She was Rachel, weeping for her children, because they were not.

=== Abschnitt 135 (chapter_129.xhtml) ===

# Chapter 129. The Cabin.
(AHAB MOVING TO GO ON DECK; PIP CATCHES HIM BY THE HAND TO FOLLOW.)
“Lad, lad, I tell thee thou must not follow Ahab now. The hour is coming when Ahab would not scare thee from him, yet would not have thee by him. There is that in thee, poor lad, which I feel too curing to my malady. Like cures like; and for this hunt, my malady becomes my most desired health. Do thou abide below here, where they shall serve thee, as if thou wert the captain. Aye, lad, thou shalt sit here in my own screwed chair; another screw to it, thou must be.”
“No, n
``` 

[From moby-dick.txt at character 160638]

``` 
ur years and a half, with only three barrels of ile, was found dead in my first floor back, with his harpoon in his side; ever since then I allow no boarders to take sich dangerous weepons in their rooms at night. So, Mr. Queequeg” (for she had learned his name), “I will just take this here iron, and keep it for you till morning. But the chowder; clam or cod to-morrow for breakfast, men?”
“Both,” says I; “and let’s have a couple of smoked herring by way of variety.”

=== Abschnitt 22 (chapter_016.xhtml) ===

# Chapter 16. The Ship.
In bed we concocted our plans for the morrow. But to my surprise and no small concern, Queequeg now gave me to understand, that he had been diligently consulting Yojo—the name of his black little god—and Yojo had told him two or three times over, and strongly insisted upon it everyway, that instead of our going together among the whaling-fleet in harbor, and in concert selecting our craft; instead of this, I say, Yojo earnestly enjoined that the selection of the ship should rest wholly with me, inasmuch as Yojo purposed befriending us; and, in order to do so, had already pitched upon a vessel, which, if left to myself, I, Ishmael, should infallibly light upon, for all the world as though it had turned out by chance; and in that vessel I must immediately ship myself, for the present irrespective of Queequeg.
I have forgotten to mention that, in many things, Queequeg placed great confidence in the excellence of Yojo’s judgment and surprising forecast of things; and cherished Yojo with considerable esteem, as a rather good sort of god, who perhaps meant well enough upon the whole, but in all cases did not succeed in his benevolent designs.
Now, this plan of Queequeg’s, or rather Yojo’s, touching the selection of our craft; I did not like that plan at all. I had not a little relied upon Queequeg’s sagacity to point out the whaler best fitted to carry us and our fortunes securely. But as all my remonstrances produc
``` 


QUESTION:
What is the name of the ship?

---
The documents mention more than one ship, so the answer depends on which one you mean:

- **The French stranger ship Stubb boards:** its name, painted in large gilt letters on the head boards, is **"Bouton de Rose"** — translated in the text as "Rose-button, or Rose-bud." It is called "this aromatic ship," with a figure-head like a drooping stalk painted green with copper spike thorns, ending in a bright red folded bulb.
- **The ship the narrator (Ishmael) is aboard:** the **Pequod** (mentioned in the passage where Stubb pulls "back towards the Pequod," and in Chapter 16 where Ishmael is told by Yojo, through Queequeg, which vessel to ship on).

No ship name is given for the "strange vessel" commanded by Captain Gardiner in the later passage — it is only compared to "Rachel, weeping for her children."
```