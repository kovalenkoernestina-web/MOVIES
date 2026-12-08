import json
import random
import streamlit as st

FILE_NAME = "movies.json"

DEFAULT_MOVIES = [
    {"title": "Інтерстеллар", "year": 2014, "duration": 169, "genre": "Фантастика", "rating": 9, "status": "подивився", "is_favorite": True},
    {"title": "Початок", "year": 2010, "duration": 148, "genre": "Бойовик", "rating": 9, "status": "подивився", "is_favorite": True},
    {"title": "Дюна: Частина друга", "year": 2024, "duration": 166, "genre": "Фантастика", "rating": 9, "status": "в планах", "is_favorite": False},
    {"title": "Темний лицар", "year": 2008, "duration": 152, "genre": "Бойовик", "rating": 10, "status": "подивився", "is_favorite": True},
    {"title": "Бійцівський клуб", "year": 1999, "duration": 139, "genre": "Драма", "rating": 9, "status": "подивився", "is_favorite": False},
    {"title": "Матриця", "year": 1999, "duration": 136, "genre": "Фантастика", "rating": 9, "status": "в планах", "is_favorite": False},
    {"title": "Оппенгеймер", "year": 2023, "duration": 180, "genre": "Біографія", "rating": 8, "status": "в планах", "is_favorite": False},
    {"title": "Вовк з Уолл-стріт", "year": 2013, "duration": 180, "genre": "Комедія", "rating": 8, "status": "подивився", "is_favorite": True},
    {"title": "Паразити", "year": 2019, "duration": 132, "genre": "Трилер", "rating": 8, "status": "в планах", "is_favorite": False},
    {"title": "Зелена миля", "year": 1999, "duration": 189, "genre": "Драма", "rating": 10, "status": "подивився", "is_favorite": True}
]

RANDOM_TITLES = [
    "Шрек", "Месники", "Гладіатор", "Джокер", "Форрест Гамп", "Кримінальне чтиво",
    "Втеча з Шоушенка", "Леон", "Сам удома", "Пірати Карибського моря", "Аватар",
    "Титанік", "Термінатор 2", "Назад у майбутнє", "Гаррі Поттер", "Володар перснів"
]

RANDOM_GENRES = ["Бойовик", "Комедія", "Драма", "Фантастика", "Трилер", "Жахи", "Пригоди"]


def load_movies():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            if data:
                return data
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    save_movies(DEFAULT_MOVIES)
    return list(DEFAULT_MOVIES)


def save_movies(movies):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(movies, file, ensure_ascii=False, indent=4)


st.set_page_config(page_title="Каталог фільмів", layout="wide")

if "last_random" not in st.session_state:
    st.session_state.last_random = None

movies = load_movies()

st.sidebar.title("Навігація")
page = st.sidebar.radio(
    "Оберіть сторінку:",
    [
        "Список фільмів",
        "Додати / Згенерувати",
        "Редагувати / Видалити",
        "Випадковий вибір",
        "Статистика"
    ]
)

if page == "Список фільмів":
    st.title("Мій каталог фільмів")

    col1, col2, col3 = st.columns([3, 2, 2])
    with col1:
        search_query = st.text_input("Пошук за назвою або жанром:")
    with col2:
        filter_mode = st.selectbox("Фільтр:", ["Усі", "Топ (8+)", "Улюблені", "Подивився", "В планах"])
    with col3:
        sort_mode = st.selectbox("Сортування:", ["Без сортування", "За рейтингом (спадання)", "За роком (новіші)"])

    c_btn1, c_btn2 = st.columns([1, 5])
    with c_btn1:
        if st.button("Перемішати список"):
            random.shuffle(movies)
            save_movies(movies)
            st.rerun()

    filtered = list(movies)

    if search_query.strip():
        q = search_query.strip().lower()
        filtered = [m for m in filtered if q in m["title"].lower() or q in m["genre"].lower()]

    if filter_mode == "Топ (8+)":
        filtered = [m for m in filtered if m["rating"] >= 8]
    elif filter_mode == "Улюблені":
        filtered = [m for m in filtered if m.get("is_favorite")]
    elif filter_mode == "Подивився":
        filtered = [m for m in filtered if m.get("status") == "подивився"]
    elif filter_mode == "В планах":
        filtered = [m for m in filtered if m.get("status") == "в планах"]

    if sort_mode == "За рейтингом (спадання)":
        filtered.sort(key=lambda m: m["rating"], reverse=True)
    elif sort_mode == "За роком (новіші)":
        filtered.sort(key=lambda m: m["year"] if isinstance(m["year"], int) else 0, reverse=True)

    if not filtered:
        st.warning("За вашим запитом фільмів не знайдено.")
    else:
        table_data = []
        for m in filtered:
            table_data.append({
                "Назва": m["title"],
                "Рік": m.get("year", "немає"),
                "Тривалість (хв)": m.get("duration", 0),
                "Жанр": m["genre"],
                "Оцінка": f"{m['rating']}/10",
                "Статус": m.get("status", "в планах"),
                "Улюблений": "★" if m.get("is_favorite") else ""
            })
        st.dataframe(table_data, use_container_width=True, hide_index=True)

elif page == "Додати / Згенерувати":
    st.title("Додати новий фільм")

    if st.button("Згенерувати випадковий фільм"):
        new_movie = {
            "title": random.choice(RANDOM_TITLES) + f" #{random.randint(1, 99)}",
            "year": random.randint(1990, 2026),
            "duration": random.randint(85, 190),
            "genre": random.choice(RANDOM_GENRES),
            "rating": random.randint(1, 10),
            "status": random.choice(["подивився", "в планах"]),
            "is_favorite": random.choice([True, False])
        }
        movies.append(new_movie)
        save_movies(movies)
        st.success(f"Згенеровано та додано: {new_movie['title']}")

    st.divider()

    with st.form("add_movie_form", clear_on_submit=True):
        title = st.text_input("Назва фільму *")
        col1, col2 = st.columns(2)
        with col1:
            year_str = st.text_input("Рік випуску (наприклад, 2024)")
            genre = st.text_input("Жанр")
        with col2:
            dur_str = st.text_input("Тривалість у хвилинах")
            rating = st.slider("Оцінка", min_value=1, max_value=10, value=8)

        col_cb1, col_cb2 = st.columns(2)
        with col_cb1:
            watched = st.checkbox("Подивився")
        with col_cb2:
            is_fav = st.checkbox("Улюблений")

        submitted = st.form_submit_button("Зберегти фільм")

        if submitted:
            if not title.strip():
                st.error("Помилка: назва фільму не може бути порожньою!")
            elif year_str.strip() and not year_str.strip().isdigit():
                st.error("Помилка: рік випуску має бути числом!")
            elif dur_str.strip() and not dur_str.strip().isdigit():
                st.error("Помилка: тривалість має бути числом!")
            else:
                new_movie = {
                    "title": title.strip(),
                    "year": int(year_str.strip()) if year_str.strip() else "немає",
                    "duration": int(dur_str.strip()) if dur_str.strip() else 0,
                    "genre": genre.strip() if genre.strip() else "не вказано",
                    "rating": rating,
                    "status": "подивився" if watched else "в планах",
                    "is_favorite": is_fav
                }
                movies.append(new_movie)
                save_movies(movies)
                st.success(f"Фільм '{new_movie['title']}' успішно додано!")

elif page == "Редагувати / Видалити":
    st.title("Редагування та видалення")

    if not movies:
        st.warning("Список фільмів порожній.")
    else:
        movie_titles = [f"{i + 1}. {m['title']} ({m.get('year', 'немає')})" for i, m in enumerate(movies)]
        selected_label = st.selectbox("Оберіть фільм:", movie_titles)
        selected_idx = movie_titles.index(selected_label)
        movie = movies[selected_idx]

        with st.form("edit_movie_form"):
            new_title = st.text_input("Назва фільму *", value=movie["title"])
            col1, col2 = st.columns(2)
            with col1:
                current_year = str(movie["year"]) if isinstance(movie.get("year"), int) else ""
                new_year_str = st.text_input("Рік випуску", value=current_year)
                new_genre = st.text_input("Жанр", value=movie["genre"])
            with col2:
                new_dur_str = st.text_input("Тривалість (хв)", value=str(movie.get("duration", 0)))
                new_rating = st.slider("Оцінка", min_value=1, max_value=10, value=int(movie["rating"]))

            col_cb1, col_cb2 = st.columns(2)
            with col_cb1:
                new_watched = st.checkbox("Подивився", value=(movie.get("status") == "подивився"))
            with col_cb2:
                new_fav = st.checkbox("Улюблений", value=movie.get("is_favorite", False))

            save_btn = st.form_submit_button("Оновити дані")

            if save_btn:
                if not new_title.strip():
                    st.error("Помилка: назва фільму не може бути порожньою!")
                elif new_year_str.strip() and not new_year_str.strip().isdigit():
                    st.error("Помилка: рік випуску має бути числом!")
                elif new_dur_str.strip() and not new_dur_str.strip().isdigit():
                    st.error("Помилка: тривалість має бути числом!")
                else:
                    movies[selected_idx] = {
                        "title": new_title.strip(),
                        "year": int(new_year_str.strip()) if new_year_str.strip() else "немає",
                        "duration": int(new_dur_str.strip()) if new_dur_str.strip() else 0,
                        "genre": new_genre.strip() if new_genre.strip() else "не вказано",
                        "rating": new_rating,
                        "status": "подивився" if new_watched else "в планах",
                        "is_favorite": new_fav
                    }
                    save_movies(movies)
                    st.success("Дані успішно оновлено!")
                    st.rerun()

        st.divider()
        if st.button("Видалити цей фільм", type="primary"):
            removed = movies.pop(selected_idx)
            save_movies(movies)
            st.warning(f"Фільм '{removed['title']}' видалено!")
            st.rerun()

elif page == "Випадковий вибір":
    st.title("Випадковий фільм на вечір")

    if not movies:
        st.warning("Список фільмів порожній.")
    else:
        only_planned = st.checkbox("Обирати тільки серед тих, що 'в планах'")

        if st.button("Обрати випадковий фільм", type="primary"):
            pool = [m for m in movies if m.get("status") == "в планах"] if only_planned else movies
            if not pool:
                st.warning("Немає фільмів зі статусом 'в планах'.")
            else:
                choices = [m for m in pool if m["title"] != st.session_state.last_random] or pool
                chosen = random.choice(choices)
                st.session_state.last_random = chosen["title"]

                st.subheader(f"{chosen['title']} ({chosen.get('year', 'немає')})")
                st.write(f"**Жанр:** {chosen['genre']}")
                st.write(f"**Тривалість:** {chosen.get('duration', 0)} хв")
                st.write(f"**Оцінка:** {chosen['rating']}/10")
                st.write(f"**Статус:** {chosen.get('status', 'в планах')}")

elif page == "Статистика":
    st.title("Статистика переглядів")

    if not movies:
        st.warning("Немає даних для статистики.")
    else:
        total = len(movies)
        watched = [m for m in movies if m.get("status") == "подивився"]
        planned = [m for m in movies if m.get("status") == "в планах"]
        total_minutes = sum(m.get("duration", 0) for m in watched)
        avg_rating = sum(m["rating"] for m in movies) / total

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Всього фільмів", total)
        c2.metric("Подивився", len(watched))
        c3.metric("У планах", len(planned))
        c4.metric("Середня оцінка", f"{round(avg_rating, 1)}/10")

        st.info(f"Загальний час переглянутих фільмів: **{total_minutes // 60} год {total_minutes % 60} хв**")