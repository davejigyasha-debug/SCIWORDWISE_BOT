import nltk
import wikipedia
import difflib
from nltk.corpus import wordnet
from nltk import pos_tag, word_tokenize

nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('wordnet')
nltk.download('omw-1.4')
def get_wordnet_info(word):
    synsets = wordnet.synsets(word)
    if not synsets:
        return None

    meaning = synsets[0].definition()
    example = synsets[0].examples()

    synonyms = set()
    antonyms = set()

    for syn in synsets:
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
            if lemma.antonyms():
                antonyms.add(lemma.antonyms()[0].name())

    return {
        "meaning": meaning,
        "example": example[0] if example else "No example available",
        "synonyms": list(synonyms),
        "antonyms": list(antonyms)
    }
def get_pos(word):
    pos = pos_tag(word_tokenize(word))[0][1]
    if pos.startswith('N'):
        return "Noun"
    elif pos.startswith('V'):
        return "Verb"
    elif pos.startswith('J'):
        return "Adjective"
    elif pos.startswith('R'):
        return "Adverb"
    else:
        return "Unknown"
    
def correct_spelling(word):
    words = list(wordnet.words())
    match = difflib.get_close_matches(word, words, n=1, cutoff=0.8)
    return match[0] if match else word
science_keywords = [
    "biology", "chemistry", "physics", "biochemistry",
    "cell", "molecule", "enzyme", "energy",
    "reaction", "genetics", "photosynthesis",
    "metabolism", "atom", "dna", "rna"
]

def is_scientific_term(word):
    try:
        summary = wikipedia.summary(word, sentences=2).lower()
        for key in science_keywords:
            if key in summary:
                return True, summary
        return False, summary
    except:
        return False, None
def sciwordwisebot(user_input):
    text = user_input.lower().strip()

    corrected = correct_spelling(text)
    if corrected != text:
        print(f"🤖 Did you mean: {corrected}?")

    # --- SCIENTIFIC CHECK ---
    is_science, wiki_summary = is_scientific_term(corrected)

    if is_science:
        print("\n🔬 SCIENTIFIC TERM DETECTED")
        print("📌 Term:", corrected)
        print("🧠 Explanation:", wiki_summary)
        return

    # --- NORMAL WORD ---
    info = get_wordnet_info(corrected)
    if not info:
        print("❌ Word not found.")
        return

    print("\n📖 NORMAL WORD")
    print("🔹 Word:", corrected)
    print("🔹 Part of Speech:", get_pos(corrected))
    print("🔹 Meaning:", info["meaning"])
    print("🔹 Example:", info["example"])
    print("🔹 Synonyms:", ", ".join(info["synonyms"][:5]))
    print("🔹 Antonyms:", ", ".join(info["antonyms"][:5]) if info["antonyms"] else "Not available")
    if __name__ == "__main__":
        print("🤖 Welcome to SciWordWiseBot")

while True:
    word = input("\nEnter a word (or type exit): ")

    if word.lower() == "exit":
        print("👋 Goodbye!")
        break

    sciwordwisebot(word)