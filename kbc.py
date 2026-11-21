
questions = [
    "Which planet is known as the Red Planet?",
    "How many days are there in a leap year?",
    "What is the capital of India?",
    "Which animal is known as the King of the Jungle?",
    "How many colours are there in a rainbow?",
    "Which is the largest ocean in the world?",
    "Who wrote the Indian national anthem?",
    "Which gas do humans need to breathe to survive?",
    "Which is the smallest continent by land area?",
    "How many players are there in a cricket team on the field?"
]

options = {
    1: {
        "A": "Earth",
        "B": "Mars",
        "C": "Venus",
        "D": "Jupiter"
    },
    2: {
        "A": "364",
        "B": "365",
        "C": "366",
        "D": "367"
    },
    3: {
        "A": "Mumbai",
        "B": "Kolkata",
        "C": "Chennai",
        "D": "New Delhi"
    },
    4: {
        "A": "Tiger",
        "B": "Lion",
        "C": "Elephant",
        "D": "Leopard"
    },
    5: {
        "A": "5",
        "B": "6",
        "C": "7",
        "D": "8"
    },
    6: {
        "A": "Atlantic Ocean",
        "B": "Indian Ocean",
        "C": "Arctic Ocean",
        "D": "Pacific Ocean"
    },
    7: {
        "A": "Mahatma Gandhi",
        "B": "Rabindranath Tagore",
        "C": "Jawaharlal Nehru",
        "D": "Bankim Chandra Chatterjee"
    },
    8: {
        "A": "Nitrogen",
        "B": "Carbon dioxide",
        "C": "Oxygen",
        "D": "Hydrogen"
    },
    9: {
        "A": "Europe",
        "B": "Australia",
        "C": "Africa",
        "D": "South America"
    },
    10: {
        "A": "9",
        "B": "10",
        "C": "11",
        "D": "12"
    }
}

answers = [
    "Mars",
    "366",
    "New Delhi",
    "Lion",
    "7",
    "Pacific Ocean",
    "Rabindranath Tagore",
    "Oxygen",
    "Australia",
    "11"
]

question_levels = [
    "Pehla Sawaal",
    "Dusra Sawaal",
    "Teesra Sawaal",
    "Chautha Sawaal",
    "Paanchwa Sawaal",
    "Chhatha Sawaal",
    "Saatwa Sawaal",
    "Aathwa Sawaal",
    "Nauwa Sawaal",
    "Daswa Sawaal"
]

prize_money = [
    "₹1,000",
    "₹2,000",
    "₹5,000",
    "₹10,000",
    "₹20,000",
    "₹40,000",
    "₹80,000",
    "₹1,60,000",
    "₹3,20,000",
    "₹6,40,000"
]

prize_money1 = [
    1000,
    2000,
    5000,
    10000,
    20000,
    40000,
    80000,
    160000,
    320000,
    640000
]


# ================= WELCOME SCREEN =================

welcome_note = " WELCOME TO KAUN BANEGA CROREPATI "
print(welcome_note.center(60, "="))

player_name = input("Aapka shubh naam kya hai?: ")

print(f"\nNamaskar {player_name}!")
print("Aapka KBC mein swagat hai.")
print("Chaliye, khel shuru karte hain!\n")


# ================= GAME FUNCTION =================

def kbc():
    i = 0
    total_winnings = 0

    while True:

        if i >= 10:
            break

        print("=" * 55)
        print(f"{question_levels[i]} for {prize_money[i]}")
        print("=" * 55)

        print(f"\n{questions[i]}\n")
        print(options[i + 1])

        answer = input("\nLock kiya jaye? (A/B/C/D): ").strip().upper()

        if answer not in options[i + 1]:
            print("\nInvalid option! Please select A, B, C or D.")
            continue

        if options[i + 1][answer] == answers[i]:
            print("\nBilkul sahi jawab!")
            print("Bahut khoob!\n")

            total_winnings += prize_money1[i]
            i += 1

        else:
            print("\nYeh jawab galat hai!")
            print(f"Sahi jawab tha: {answers[i]}")
            break

    return i, total_winnings


# ================= FINAL RESULT FUNCTION =================

def greet(i, j):

    print("\n" + "=" * 55)
    print("              KBC GAME OVER")
    print("=" * 55)

    if i == 10:
        print(f"\nShandaar {player_name}!")
        print("Aapne sabhi 10 sawaalon ke sahi jawab diye!")
        print("Aap KBC ke maha vijeta hain!")

    elif i > 0:
        print(f"\nBahut khoob {player_name}!")
        print(f"Aapne {i} sawaalon ke sahi jawab diye.")

    else:
        print(f"\nAfsoos {player_name}!")
        print("Aaj aapka KBC ka safar yahin samaapt hota hai.")

    print(f"\nAapki kul jeeti hui dhanrashi: ₹{j:,}")
    print("\nKBC mein hissa lene ke liye dhanyavaad!")
    print("=" * 55)


# ================= START GAME =================

i, j = kbc()

greet(i, j)
