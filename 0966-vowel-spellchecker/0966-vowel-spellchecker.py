class Solution:
    def spellchecker(self, wordlist, queries):
        exact = set(wordlist)

        case_map = {}
        vowel_map = {}

        def devowel(word):
            word = word.lower()
            result = ""

            for ch in word:
                if ch in "aeiou":
                    result += "*"
                else:
                    result += ch

            return result

        for word in wordlist:
            lower = word.lower()

            if lower not in case_map:
                case_map[lower] = word

            pattern = devowel(word)

            if pattern not in vowel_map:
                vowel_map[pattern] = word

        answer = []

        for query in queries:
            if query in exact:
                answer.append(query)

            elif query.lower() in case_map:
                answer.append(case_map[query.lower()])

            elif devowel(query) in vowel_map:
                answer.append(vowel_map[devowel(query)])

            else:
                answer.append("")

        return answer