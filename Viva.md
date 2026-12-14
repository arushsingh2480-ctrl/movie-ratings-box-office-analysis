# Presentation and viva guide

**Opening (30 seconds).** “Mera project ek simple question poochta hai: kya audience ko zyada pasand aane wali movie box office par bhi zyada kamati hai? Maine TMDB ke 4,803 records se 4,795 released films select ki. Fir rating, budget aur worldwide gross ko movie ID se match kiya.”

**Dashboard demo (45 seconds).** Dashboard kholo. Pehle 4,795 film count dikhao. Animation select karo: 234 movies, jinmein 191 ka gross available hai. Decade bar par click karo aur saal-wise trend dikhao. Reset dabao, phir Avatar ki row kholo: $2,787,965,087 gross minus $237,000,000 budget = $2,550,965,087.

**Conclusion (15 seconds).** “Rating aur gross ka rank correlation 0.114 tha. Budget aur gross ke liye 0.678 mila, alag eligible sample par. Is snapshot mein rating akeli collection samajhne ke liye kaafi nahi thi.”

| Examiner pooch sakte hain | Simple answer |
|---|---|
| Title ki jagah ID se join kyun? | Remakes ka naam same ho sakta hai. Unique TMDB ID ki wajah se har movie ka sahi match milta hai. |
| Ek movie Action aur Adventure dono ho toh? | Dono genre averages mein ek-ek baar count hogi. Overall total movie table se aata hai, isliye film ek baar count hogi. |
| Revenue 0 hai toh loss maan lo? | Source mein 0 ko unknown maana. Budget se 0 subtract karke loss dikhane se ranking misleading hoti. |
| Mean aur median mein kya farq hai? | Mean sab amounts ka sum / count hai. Median sorted list ki middle value hai. Kuch blockbusters mean ko upar kheench sakte hain. |
| Average rating mein vote count se multiply kyun nahi kiya? | Question average film score ke baare mein tha. Har film ko equal weight diya. Vote-weighted average alag question answer karta. |
| Spearman kya karta hai? | Dono columns ke ranks compare karta hai. Agar better-rated movies consistently zyada earn karti, ranks kaafi similar hote. |
| Verification ka ek example? | Western genre mein valid ratings ka sum 506.6 aur count 79. Divide karo toh 6.413. Revenue ke liye count 61 hai kyunki sab films ka gross available nahi tha. |
| Profit proxy actual profit se kyun alag hai? | Gross ka kuch hissa cinema rakhta hai. Marketing aur distribution costs bhi budget field mein available nahi hain. |
| Kya ye 2026 tak ki top 10 hai? | Ye TMDB 5000 snapshot ke released titles ki ranking hai. Latest releases aur updated lifetime collections alag ho sakte hain. |
