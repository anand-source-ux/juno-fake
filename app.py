import streamlit as st
import pandas as pd
import random
import time

# ---------------------------------
# PAGE CONFIG
# ---------------------------------
st.set_page_config(
    page_title="BoardGame Buddy",
    page_icon="🎲",
    layout="wide"
)

# ---------------------------------
# SESSION STATE
# ---------------------------------
if "points" not in st.session_state:
    st.session_state.points = 0

if "badges" not in st.session_state:
    st.session_state.badges = ["🎲 Beginner"]

# ---------------------------------
# SIDEBAR
# ---------------------------------
st.sidebar.title("🎲 BoardGame Buddy")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Dashboard",
        "📚 Learn Games",
        "🧠 Quiz",
        "🏅 Badge Vault",
        "🎯 Daily Challenge",
        "🎡 Spin Wheel",
        "⏱ Game Timer",
        "🏆 Leaderboard"
    ]
)

# ---------------------------------
# DASHBOARD
# ---------------------------------
if page == "🏠 Dashboard":

    st.title("🎲 BoardGame Buddy Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("⭐ Points", st.session_state.points)
    col2.metric("🏅 Badges", len(st.session_state.badges))
    col3.metric("🔥 Streak", "5 Days")

    st.progress(min(st.session_state.points / 200, 1.0))

    st.info("Learn board games, take quizzes, earn badges and become a Rule Master!")

# ---------------------------------
# LEARN GAMES
# ---------------------------------
elif page == "📚 Learn Games":

    st.title("📚 Learn Board Games")

    game = st.selectbox(
        "Select a Game",
        ["Chess", "Uno", "Monopoly", "Ludo"]
    )

    if game == "Chess":
        st.header("♟ Chess")
        st.write("""
        Chess is played by two players.
        Goal: Checkmate the opponent's king.
        Pieces:
        - King
        - Queen
        - Bishop
        - Knight
        - Rook
        - Pawn
        """)

    elif game == "Uno":
        st.header("🟥 Uno")
        st.write("""
        Match colors and numbers.
        First player to get rid of all cards wins.
        """)

    elif game == "Monopoly":
        st.header("🏦 Monopoly")
        st.write("""
        Buy properties and collect rent.
        Become the richest player.
        """)

    elif game == "Ludo":
        st.header("🎯 Ludo")
        st.write("""
        Move all your tokens home before opponents.
        """)

# ---------------------------------
# QUIZ
# ---------------------------------
elif page == "🧠 Quiz":

    st.title("🧠 Board Game Quiz")

    q1 = st.radio(
        "How many players can play Uno?",
        ["2-10", "20", "50"]
    )

    q2 = st.radio(
        "How many kings are there in Chess?",
        ["1", "2", "4"]
    )

    if st.button("Submit Quiz"):

        score = 0

        if q1 == "2-10":
            score += 1

        if q2 == "1":
            score += 1

        st.success(f"Score: {score}/2")

        points_earned = score * 20
        st.session_state.points += points_earned

        st.info(f"You earned {points_earned} points!")

        if score == 2:
            if "🧠 Quiz Master" not in st.session_state.badges:
                st.session_state.badges.append("🧠 Quiz Master")

# ---------------------------------
# BADGE VAULT
# ---------------------------------
elif page == "🏅 Badge Vault":

    st.title("🏅 Badge Vault")

    for badge in st.session_state.badges:
        st.success(badge)

# ---------------------------------
# DAILY CHALLENGE
# ---------------------------------
elif page == "🎯 Daily Challenge":

    st.title("🎯 Daily Challenge")

    challenges = [
        "Learn Chess Rules",
        "Complete Uno Quiz",
        "Teach a Friend a Game",
        "Earn 20 Points",
        "Watch a Tutorial"
    ]

    if st.button("Generate Challenge"):
        challenge = random.choice(challenges)
        st.info(challenge)

# ---------------------------------
# SPIN WHEEL
# ---------------------------------
elif page == "🎡 Spin Wheel":

    st.title("🎡 Lucky Spin")

    rewards = [
        ("10 Points",10),
        ("20 Points",20),
        ("50 Points",50),
        ("New Badge",0)
    ]

    if st.button("SPIN NOW"):

        reward = random.choice(rewards)

        if reward[0] == "New Badge":

            badge = "🎁 Lucky Spinner"

            if badge not in st.session_state.badges:
                st.session_state.badges.append(badge)

            st.success("You won a new badge!")

        else:

            st.session_state.points += reward[1]

            st.success(f"You won {reward[0]}!")

# ---------------------------------
# TIMER
# ---------------------------------
elif page == "⏱ Game Timer":

    st.title("⏱ Game Timer")

    seconds = st.slider(
        "Choose Duration",
        10,
        120,
        30
    )

    if st.button("Start Timer"):

        timer_placeholder = st.empty()

        for i in range(seconds, 0, -1):

            timer_placeholder.metric(
                "Time Remaining",
                f"{i} sec"
            )

            time.sleep(1)

        st.balloons()
        st.success("⏰ Time Up!")

# ---------------------------------
# LEADERBOARD
# ---------------------------------
elif page == "🏆 Leaderboard":

    st.title("🏆 Leaderboard")

    leaderboard = pd.DataFrame(
        {
            "Player": [
                "Alex",
                "Sam",
                "John",
                "Emma",
                "Sophia"
            ],
            "Points": [
                250,
                220,
                180,
                150,
                120
            ]
        }
    )

    st.dataframe(
        leaderboard,
        use_container_width=True
    )

    st.caption("Future version: Connect to database and show real users.")