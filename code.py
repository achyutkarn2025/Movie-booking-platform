"""
🎬 CINEVERSE - Crazy Movie Booking Platform
Streamlit App deployed via GitHub
"""

import streamlit as st
from datetime import datetime, timedelta
import random

# Page Configuration
st.set_page_config(
    page_title="🎬 CineVerse - Movie Booking",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for crazy UI/UX
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        animation: gradient 15s ease infinite;
        background-size: 400% 400%;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .main-header {
        font-family: 'Orbitron', sans-serif;
        font-size: 5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(45deg, #FFD700, #FF1493, #00FFFF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: glow 2s ease-in-out infinite alternate;
        text-shadow: 0 0 20px rgba(255, 215, 0, 0.8);
    }
    
    @keyframes glow {
        from { filter: brightness(1) drop-shadow(0 0 20px #FFD700); }
        to { filter: brightness(1.5) drop-shadow(0 0 40px #FF1493); }
    }
    
    .movie-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1), rgba(255,255,255,0.05));
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 20px;
        border: 2px solid rgba(255,255,255,0.3);
        transition: all 0.3s ease;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .movie-card:hover {
        transform: scale(1.05) rotate(2deg);
        box-shadow: 0 10px 40px rgba(255, 215, 0, 0.6);
        border-color: #FFD700;
    }
    
    .ticker {
        background: rgba(0,0,0,0.7);
        color: #00FF00;
        padding: 10px;
        font-family: 'Courier New', monospace;
        border-radius: 10px;
        text-align: center;
        font-weight: bold;
    }
    
    .screen {
        background: linear-gradient(to bottom, #FFFFFF, #CCCCCC);
        height: 20px;
        border-radius: 50%;
        margin: 30px auto;
        box-shadow: 0 5px 20px rgba(255,255,255,0.5);
    }
    
    div[data-testid="stButton"] button {
        background: linear-gradient(45deg, #FF1493, #00FFFF);
        color: white;
        font-weight: bold;
        border-radius: 10px;
        border: none;
        padding: 10px 20px;
        font-size: 1rem;
        transition: all 0.3s;
    }
    
    div[data-testid="stButton"] button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(255, 20, 147, 0.8);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'booking_step' not in st.session_state:
    st.session_state.booking_step = 'movies'
if 'selected_movie' not in st.session_state:
    st.session_state.selected_movie = None
if 'selected_time' not in st.session_state:
    st.session_state.selected_time = None
if 'selected_seats' not in st.session_state:
    st.session_state.selected_seats = []
if 'bookings' not in st.session_state:
    st.session_state.bookings = []

# Movie Database
MOVIES = [
    {
        "id": 1,
        "title": "🏜️ Dune: Part Three",
        "genre": "Sci-Fi Epic",
        "rating": 9.1,
        "duration": "165 min",
        "trending": 98,
        "price": 15,
        "description": "The spice must flow in this mind-bending finale",
        "color": "linear-gradient(135deg, #FF8C00, #FFD700)"
    },
    {
        "id": 2,
        "title": "🌃 Neon Tokyo",
        "genre": "Cyberpunk Action",
        "rating": 8.7,
        "duration": "142 min",
        "trending": 95,
        "price": 14,
        "description": "Virtual reality meets reality in 2045",
        "color": "linear-gradient(135deg, #FF1493, #9D00FF)"
    },
    {
        "id": 3,
        "title": "🎭 The Last Symphony",
        "genre": "Musical Drama",
        "rating": 9.4,
        "duration": "138 min",
        "trending": 89,
        "price": 13,
        "description": "When music becomes the only language",
        "color": "linear-gradient(135deg, #00BFFF, #00FFFF)"
    },
    {
        "id": 4,
        "title": "💎 Quantum Heist",
        "genre": "Thriller",
        "rating": 8.9,
        "duration": "128 min",
        "trending": 92,
        "price": 15,
        "description": "Steal from parallel universes",
        "color": "linear-gradient(135deg, #00FF00, #32CD32)"
    },
    {
        "id": 5,
        "title": "👽 Cosmic Horror",
        "genre": "Horror",
        "rating": 8.5,
        "duration": "115 min",
        "trending": 87,
        "price": 12,
        "description": "Not all space discoveries are friendly",
        "color": "linear-gradient(135deg, #FF0000, #FF4500)"
    },
    {
        "id": 6,
        "title": "💕 Love in Hyperspace",
        "genre": "Romantic Comedy",
        "rating": 7.8,
        "duration": "105 min",
        "trending": 76,
        "price": 11,
        "description": "Swiping right across galaxies",
        "color": "linear-gradient(135deg, #FF69B4, #FFB6C1)"
    }
]

def generate_showtimes():
    """Generate dynamic showtimes"""
    now = datetime.now()
    times = []
    for i in range(6):
        showtime = now + timedelta(hours=i*2)
        times.append({
            "time": showtime.strftime("%I:%M %p"),
            "format": random.choice(["IMAX 3D", "Dolby Atmos", "4DX", "IMAX"]),
            "available": random.randint(20, 100),
            "datetime": showtime
        })
    return times

def generate_seats():
    """Generate seat layout"""
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
    seats = []
    for row in rows:
        for num in range(1, 13):
            seat_id = f"{row}{num}"
            is_booked = random.random() > 0.7
            is_vip = row in ['F', 'G', 'H']
            seats.append({
                "id": seat_id,
                "row": row,
                "number": num,
                "booked": is_booked,
                "vip": is_vip
            })
    return seats

# Header
st.markdown('<h1 class="main-header">🎬 CINEVERSE 🎬</h1>', unsafe_allow_html=True)
st.markdown('<h3 style="text-align: center; color: #00FFFF; font-family: Orbitron;">Experience Movies Beyond Reality</h3>', unsafe_allow_html=True)

# Real-time ticker
current_time = datetime.now()
col1, col2, col3 = st.columns([1,1,1])
with col1:
    st.markdown(f'<div class="ticker">🕐 {current_time.strftime("%I:%M:%S %p")}</div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="ticker">📅 {current_time.strftime("%B %d, %Y")}</div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="ticker">🎟️ {len(st.session_state.bookings)} Bookings Today</div>', unsafe_allow_html=True)

st.markdown("---")

# STEP 1: Movie Selection
if st.session_state.booking_step == 'movies':
    st.markdown('<h2 style="text-align: center; color: #FFD700; font-size: 3rem;">🔥 NOW SHOWING - HOT RELEASES 🔥</h2>', unsafe_allow_html=True)
    
    cols = st.columns(3)
    for idx, movie in enumerate(MOVIES):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="movie-card" style="background: {movie['color']};">
                <h2 style="font-size: 2rem; margin-bottom: 10px;">{movie['title']}</h2>
                <p style="font-size: 1rem; margin-bottom: 10px;">{movie['description']}</p>
                <p><strong>⚡ Genre:</strong> {movie['genre']}</p>
                <p><strong>⭐ Rating:</strong> {movie['rating']}/10</p>
                <p><strong>🕐 Duration:</strong> {movie['duration']}</p>
                <p><strong>📈 Trending:</strong> {movie['trending']}%</p>
                <p style="font-size: 2rem;"><strong>💰 ${movie['price']}</strong></p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"🎟️ BOOK NOW", key=f"book_{movie['id']}", use_container_width=True):
                st.session_state.selected_movie = movie
                st.session_state.booking_step = 'showtime'
                st.rerun()

# STEP 2: Showtime Selection
elif st.session_state.booking_step == 'showtime':
    if st.button("← Back to Movies"):
        st.session_state.booking_step = 'movies'
        st.rerun()
    
    movie = st.session_state.selected_movie
    st.markdown(f'<h2 style="color: #FFD700; font-size: 3rem;">{movie["title"]}</h2>', unsafe_allow_html=True)
    st.markdown(f'<p style="font-size: 1.5rem; color: white;">{movie["description"]}</p>', unsafe_allow_html=True)
    
    st.markdown('<h3 style="color: #00FFFF; font-size: 2rem;">🕐 SELECT YOUR SHOWTIME</h3>', unsafe_allow_html=True)
    
    showtimes = generate_showtimes()
    cols = st.columns(3)
    
    for idx, show in enumerate(showtimes):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="movie-card">
                <h3 style="font-size: 2rem;">{show['time']}</h3>
                <p><strong>{show['format']}</strong></p>
                <p>👥 {show['available']} seats left</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Select {show['time']}", key=f"time_{idx}", use_container_width=True):
                st.session_state.selected_time = show
                st.session_state.booking_step = 'seats'
                st.rerun()

# STEP 3: Seat Selection
elif st.session_state.booking_step == 'seats':
    if st.button("← Back to Showtimes"):
        st.session_state.booking_step = 'showtime'
        st.rerun()
    
    st.markdown('<h2 style="text-align: center; color: #FFD700; font-size: 3rem;">🎭 SELECT YOUR SEATS 🎭</h2>', unsafe_allow_html=True)
    
    # Screen
    st.markdown('<div class="screen" style="width: 70%; margin: 20px auto;"></div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #00FFFF; font-size: 1.5rem;">SCREEN</p>', unsafe_allow_html=True)
    
    # Legend
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("🟢 Available")
    with col2:
        st.markdown("🟡 Selected")
    with col3:
        st.markdown("🔴 Booked")
    with col4:
        st.markdown("🟣 VIP (+$5)")
    
    # Generate seats if not exists
    if 'seats' not in st.session_state:
        st.session_state.seats = generate_seats()
    
    seats = st.session_state.seats
    rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
    
    for row in rows:
        st.markdown(f"<p style='text-align: center; color: white;'><strong>Row {row}</strong></p>", unsafe_allow_html=True)
        row_seats = [s for s in seats if s['row'] == row]
        seat_cols = st.columns(12)
        
        for idx, seat in enumerate(row_seats):
            with seat_cols[idx]:
                if seat['booked']:
                    st.button("🔴", key=f"seat_{seat['id']}", disabled=True, use_container_width=True)
                else:
                    icon = "🟡" if seat['id'] in st.session_state.selected_seats else ("🟣" if seat['vip'] else "🟢")
                    if st.button(icon, key=f"seat_{seat['id']}", use_container_width=True):
                        if seat['id'] in st.session_state.selected_seats:
                            st.session_state.selected_seats.remove(seat['id'])
                        else:
                            st.session_state.selected_seats.append(seat['id'])
                        st.rerun()
    
    # Booking Summary
    if st.session_state.selected_seats:
        st.markdown("---")
        total = 0
        for seat_id in st.session_state.selected_seats:
            seat = next(s for s in seats if s['id'] == seat_id)
            price = st.session_state.selected_movie['price'] + (5 if seat['vip'] else 0)
            total += price
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #FF1493, #9D00FF); padding: 30px; border-radius: 20px; text-align: center;">
            <h3 style="color: white;">Selected Seats: {', '.join(st.session_state.selected_seats)}</h3>
            <h2 style="color: #FFD700; font-size: 3rem;">Total: ${total}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🎟️ CONFIRM BOOKING 🎟️", use_container_width=True):
            booking = {
                "movie": st.session_state.selected_movie['title'],
                "time": st.session_state.selected_time['time'],
                "seats": st.session_state.selected_seats.copy(),
                "total": total,
                "date": current_time.strftime("%B %d, %Y")
            }
            st.session_state.bookings.append(booking)
            st.session_state.booking_step = 'confirmation'
            st.rerun()

# STEP 4: Confirmation
elif st.session_state.booking_step == 'confirmation':
    st.balloons()
    st.markdown("""
    <div style="background: linear-gradient(135deg, #00FF00, #32CD32); padding: 50px; border-radius: 30px; text-align: center;">
        <h1 style="font-size: 5rem;">🎉</h1>
        <h1 style="font-size: 4rem; color: white;">BOOKING CONFIRMED!</h1>
        <p style="font-size: 2rem; color: white; margin-top: 20px;">Check your email for tickets!</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    last_booking = st.session_state.bookings[-1]
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.1); padding: 30px; border-radius: 20px; backdrop-filter: blur(10px);">
        <h2 style="color: #FFD700;">Booking Details</h2>
        <p style="font-size: 1.5rem;"><strong>Movie:</strong> {last_booking['movie']}</p>
        <p style="font-size: 1.5rem;"><strong>Time:</strong> {last_booking['time']}</p>
        <p style="font-size: 1.5rem;"><strong>Seats:</strong> {', '.join(last_booking['seats'])}</p>
        <p style="font-size: 1.5rem;"><strong>Date:</strong> {last_booking['date']}</p>
        <h2 style="color: #00FF00; font-size: 3rem;">Total: ${last_booking['total']}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🎬 BOOK ANOTHER MOVIE", use_container_width=True):
        st.session_state.booking_step = 'movies'
        st.session_state.selected_movie = None
        st.session_state.selected_time = None
        st.session_state.selected_seats = []
        st.session_state.seats = None
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: white; padding: 20px;">
    <p style="font-size: 1.2rem;">🎬 CineVerse - Where Movies Come Alive 🎬</p>
    <p>Powered by Streamlit | Real-Time Movie Booking | 24/7 Support</p>
</div>
""", unsafe_allow_html=True)
