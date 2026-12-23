import streamlit as st
import pandas as pd

st.title("Messi's Future Achievements")
st.write("pls pls pls i want this to happen plsssss i need happiness bjwebegweygy")

df = pd.DataFrame({"emotions": ["Yayyy CWC spot secured", "Niceee", "Greate!", "UNBELIVEABLE!!!!", "Consistency maintained", "HOPE!??!!", "YESSSSSSSSSSSSSS!!"],
                    "trophy count": [50, 51, 52, 53, 54, 55, 56], 
                    "win rate %": [40, 60, 63, 20, 30, 10, 50],
                    "titles": ["Concacaf Cup", "Leagues Cup", "US Open Cup", "Intercontinental", "Supporters Shield + MLS Cup", "Club World Cup", "World Cup"]
                    })

st.dataframe(df)

st.table(df.head(2))

st.metric("Ballon d'Or he can win", 3, delta=1)

st.success("HE WINS THEM ALL AND IM HAPPY")
st.warning("his team is bad and they let him down")
st.error("im done")

options = ["all"] + sorted(df["titles"].unique())
chosen_type = st.selectbox("titles", options)


if chosen_type != "all":
    filtered = df[df["trophy"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing", len(filtered))

threshold = st.slider("Bad InterMiami's Win Rates Threshold", 0, 50, 100)
above_threshold = df[df["win rate %"] >= threshold]
st.write(f"{len(above_threshold)} title(s) with {threshold}+ win rate %")

show_only_win = st.checkbox("Show only titles with high win rates")
if show_only_win:
    st.dataframe(df[df["win rate %"] >= 50])
else:
    st.dataframe(df)



titles = sorted(df["titles"].unique())
chosen = st.multiselect("Titles", titles, default=titles)
minimum = st.number_input("Minimum win rate", min_value=0, value=0, step=1)

filtered = df[df["titles"].isin(chosen) & (df["win rate %"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("emotions")["win rate %"])
    st.dataframe(filtered, hide_index=True)




