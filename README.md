# Η αυλή με τα 9 παιχνίδια

Παιχνίδια για παιδιά 4–6 ετών, χωρίς διαφημίσεις και χωρίς λογαριασμό. Το site είναι στατικό (ένα αρχείο HTML) και το σερβίρει ένας Cloudflare Worker.

Περιέχει 9 παιχνίδια: κυνηγητό με σκύλο, γάτα και ποντίκι, αριθμούς, βελάκια-κώδικα, γράμματα, ιστορίες σε σειρά, μνήμη, μουσική, λαβύρινθο και ζωγραφική.

## Δομή

| Αρχείο | Τι κάνει |
| --- | --- |
| `src/index.html` | Το παιχνίδι. Για νέα έκδοση αλλάζεις μόνο αυτό. |
| `src/head.html` | Γραμμές που μπαίνουν στο `<head>`: noindex, εικονίδια, εγκατάσταση στο κινητό. |
| `scripts/build.py` | Φτιάχνει το `public/index.html` από τα δύο παραπάνω. |
| `public/` | Ό,τι ανεβαίνει στο Cloudflare: σελίδα, εικονίδια, `manifest`, `sw.js` για παιχνίδι χωρίς ίντερνετ, `robots.txt`, `_headers`. |
| `wrangler.jsonc` | Ο Worker `avli-games`, μόνο με στατικά αρχεία. |
| `.github/workflows/deploy.yml` | Κάθε push στο `main` κάνει deploy. |

## Πρώτο στήσιμο

1. Στο repo: **Settings → Secrets and variables → Actions → New repository secret**. Όνομα `CLOUDFLARE_API_TOKEN` και τιμή ένα Cloudflare API token με δικαίωμα επεξεργασίας Workers (πρότυπο «Edit Cloudflare Workers»).
2. **Actions → Deploy στο Cloudflare → Run workflow**. Από εκεί και πέρα, κάθε push στο `main` κάνει deploy μόνο του.
3. Το site ανοίγει στο `https://avli-games.<το-subdomain-σου>.workers.dev`.

Αν το token έχει πρόσβαση σε πάνω από έναν λογαριασμό Cloudflare, πρόσθεσε και το secret `CLOUDFLARE_ACCOUNT_ID` και βγάλε το `#` από τη γραμμή `accountId` στο workflow.

## Νέα έκδοση του παιχνιδιού

Αντικατάστησε το `src/index.html` με το νέο αρχείο και κάνε push. Το workflow ξαναφτιάχνει το `public/index.html` και το ανεβάζει.

Τοπική δοκιμή:

```
python3 scripts/build.py
npx wrangler dev
```

## Στο κινητό

- **Android (Chrome):** μενού ⋮ → «Προσθήκη στην αρχική οθόνη». Ανοίγει σε πλήρη οθόνη, οριζόντια.
- **iPhone/iPad (Safari):** Κοινοποίηση → «Προσθήκη στην οθόνη Αφετηρίας». Έτσι ανοίγει χωρίς τις μπάρες του Safari, που αλλιώς δεν κρύβονται.
- Μετά την πρώτη φορά, παίζει και χωρίς ίντερνετ. Η φωνή είναι η ελληνική φωνή της συσκευής. Αν δεν υπάρχει, οι οδηγίες φαίνονται γραμμένες και το χεράκι δείχνει τι να κάνει το παιδί.

## Χωρίς μηχανές αναζήτησης

Το site δεν εμφανίζεται σε μηχανές αναζήτησης: `robots.txt` που απαγορεύει τα πάντα, `X-Robots-Tag: noindex` σε κάθε απάντηση, και `<meta name="robots" content="noindex, nofollow">`.
