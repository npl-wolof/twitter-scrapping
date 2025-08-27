import pandas as pd
import re
import emoji
from ftfy import fix_text

def clean_tweet(tweet):
    if pd.isna(tweet):
        return ""
    # 1. Corriger encodage
    tweet = fix_text(tweet)
    # 2. Minuscule
    tweet = tweet.lower()
    # 3. Supprimer liens, mentions, hashtags
    tweet = re.sub(r"http\S+|www\S+|https\S+", "", tweet)
    tweet = re.sub(r"@\w+", "", tweet)
    tweet = re.sub(r"#\w+", "", tweet)
    # 4. Supprimer emojis
    tweet = emoji.replace_emoji(tweet, replace="")
    # 5. Nettoyer ponctuation excessive
    tweet = re.sub(r"[!?]{2,}", "!", tweet)
    tweet = re.sub(r"\.{2,}", ".", tweet)
    # 6. Supprimer espaces multiples
    tweet = re.sub(r"\s+", " ", tweet).strip()
    return tweet

if __name__ == "__main__":
    # Charger dataset brut
    df = pd.read_csv("dataset.csv")

    # Nettoyer la colonne Tweet
    df["Tweet"] = df["Tweet"].apply(clean_tweet)

    # Garder uniquement le texte nettoyé et la classe
    final_df = df[["Tweet", "Class"]]

    # Sauvegarder dataset final
    final_df.to_csv("data/final_dataset.csv", index=False)

    print("✅ Dataset final créé : data/final_dataset.csv")
    print(final_df.head())
