import math

class ValidationError(ValueError):
    """User input validation error"""

class App:
    def __init__(self, alphabet: str) -> None:
        if not isinstance(alphabet, str):
            raise ValidationError("The alphabet must be a string")
        if not alphabet:
            raise ValidationError("The alphabet must not be empty")
        if len(set(alphabet)) != len(alphabet):
            raise ValidationError("The alphabet must not contain repeating characters")
        self.alphabet = alphabet
        self._char_order = {ch: idx for idx, ch in enumerate(alphabet)}

    def get_permutation_number(self, word: str) -> None:
        if not isinstance(word, str):
            raise ValidationError("Word must be a string")
        if not word:
            raise ValidationError("Word must not be empty")
        if not all(x in self._char_order for x in word):
            raise ValidationError("Word contains characters that are not in the alphabet")
        if len(word) != len(self.alphabet):
            raise ValidationError(
                f"Word length ({len(word)}) must match alphabet length ({len(self.alphabet)})"
            )
        if len(set(word)) != len(word):
            raise ValidationError("Word must not contain repeating characters")

        n = len(word)
        rank = 0
        for i in range(n):
            smaller_count = sum(
                1 for j in range(i + 1, n)
                if self._char_order[word[j]] < self._char_order[word[i]]
            )
            rank += smaller_count * math.factorial(n - 1 - i)
        print(rank + 1)

    def get_permutation(self, rank: str) -> None:
        if not isinstance(rank, str):
            raise ValidationError("Permutation number must be a string")
        if not rank:
            raise ValidationError("Permutation number must not be empty")
        if not (rank.isascii() and rank.isdigit()):
            raise ValidationError("Permutation number must contain only digits (0-9)")

        try:
            rank_num = int(rank)
        except ValueError:
            raise ValidationError("Permutation number is too large")

        n = len(self.alphabet)
        max_rank = math.factorial(n)
        if rank_num > max_rank or rank_num < 1:
            raise ValidationError(f"Permutation number must be between 1 and {max_rank}")

        letters = list(self.alphabet)
        rank_num -= 1
        word = []
        for i in range(n):
            fact = math.factorial(n - 1 - i)
            index = rank_num // fact
            rank_num %= fact
            word.append(letters.pop(index))
        print("".join(word))

    def _handle_step(self, mode: str) -> None:
        if mode not in ("1", "2"):
            raise ValidationError("Invalid mode, please enter 1 or 2")
        if mode == "1":
            word = input("Enter the word to find its permutation number: ")
            self.get_permutation_number(word)
        elif mode == "2":
            rank = input("Enter the permutation number: ")
            self.get_permutation(rank)

    def run(self) -> None:
        while True:
            try:
                mode = input(
                    "Select the operating mode "
                    "(1: word -> number of the corresponding permutation, "
                    "2: number -> corresponding permutation): "
                )
                self._handle_step(mode)
            except ValidationError as err:
                print(f"Validation error: {err}")

if __name__ == "__main__":
    while True:
        try:
            alf = input("Enter the alphabet: ")
            App(alf).run()
        except ValidationError as err:
            print(f"Validation error: {err}")