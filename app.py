import streamlit as st
import preprocessor,helper
import matplotlib.pyplot as plt
import seaborn as sns


st.sidebar.title("Whatsapp Chat")
uploaded_file = st.sidebar.file_uploader("Choose a file")

if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocessor(data)
    # st.dataframe(df)

    user_list=df["user"].unique().tolist()
    user_list.remove("group_notification")
    user_list.sort()
    user_list.insert(0,"Overall")
    selected_user = st.sidebar.selectbox("Show Analysis wrt", user_list)

    if st.sidebar.button("Show Analysis"):
        message_num, word_count,Meida_file_num, num_links_shared=helper.fetch_data(selected_user,df)
        st.title("Top Statistics")
        col_1, col_2, col_3, col_4= st.columns(4)
        with col_1:
            st.header("Total message")
            st.title(message_num)
        
        with col_2:
            st.header("word Count")
            st.title(word_count)
        with col_3:
            st.header("Media Message")
            st.title(Meida_file_num)

        with col_4:
            st.header("Links Shared")
            st.title(num_links_shared)

        #monthly_timeline
        st.title("Monthly Analysis")
        timeline = helper.monthly_timeline(selected_user,df)
        fig,ax = plt.subplots()
        ax.plot(timeline["time"], timeline["message"],color="red")
        plt.xticks(rotation="vertical")
        st.pyplot(fig)

        #daily_timeline
        st.title("Daily Timeline")
        daily_timeline = helper.daily_timeline(selected_user,df)
        fig,ax=plt.subplots()
        ax.plot(daily_timeline["only_date"],daily_timeline["message"], color="green")
        plt.xticks(rotation = "vertical")
        st.pyplot(fig)

        #most busy day
        st.title("Activity Map")
        col1,col2 = st.columns(2)

        with col1:
            st.header("Most Busy Day")
            busy_day = helper.daily_active_user(selected_user,df)

            fig,ax = plt.subplots()
            ax.bar(busy_day['day_name'], busy_day['count'])
            plt.xticks(rotation="vertical")
            st.pyplot(fig)
        
        # month activity map

        with col2:
            st.header("Most Busy Month")
            busy_month = helper.month_activity_map(selected_user,df)

            fig,ax = plt.subplots()
            ax.bar(busy_month['month'], busy_month['count'],color="orange")
            plt.xticks(rotation="vertical")
            st.pyplot(fig)
        
        st.title("Weekly Activity Map ")
        # the graph of seaborn are also created as matplotlib
        user_heatmap =helper.activity_heatmap(selected_user,df)
        fig,ax=plt.subplots()
        ax= sns.heatmap(user_heatmap)
        st.pyplot(fig)

        #finding most busy users
        if selected_user == "Overall":
            st.title("Most Busy Users")
            x, new_df = helper.most_busy_user(df)
            fig, ax = plt.subplots()
            col_1, col_2 = st.columns(2)

            with col_1:
                ax.bar(x.index,x.values,color = 'red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col_2:
                st.dataframe(new_df)

        #WordCloud
        df_wc=helper.create_wordcloud(selected_user,df)
        st.title("Wordcloud")
        fig,ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #most common words
        most_common_df = helper.most_common_words(selected_user,df)
        st.title("Most Common Words")
        fig,ax = plt.subplots()
        ax.bar(most_common_df[0],most_common_df[1])
        plt.xticks(rotation="vertical")
        st.pyplot(fig)

        #st.dataframe(most_common_df)


        #emoji
        emoji_df = helper.emoji_helper(selected_user,df)
        st.title("Most Emoji Used")
        # st.dataframe(emoji_df)

        col_1, col_2 = st.columns(2)

        with col_1:
            st.dataframe(emoji_df)
        with col_2:
            fig,ax = plt.subplots()
            ax.pie(emoji_df[1].head(10),labels=emoji_df[0].head(10), autopct= "%0.2f")
            st.pyplot(fig)

        
else:
    st.info("Please upload a WhatsApp chat file to see the data")
