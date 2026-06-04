def validasi_tweet(teks_input):
    if len(teks_input) <= 140:
        return teks_input
    else:
        return teks_input[:140] + "..."


tweet = "A" * 150

hasil = validasi_tweet(tweet)
print(hasil)