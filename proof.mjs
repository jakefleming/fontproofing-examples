async function get(url) {
  const response = await fetch(url)
  if (!response.ok) throw Error(response.statusText)
  return response.json()
}
const language = process.argv[2] || 'Japanese'
const query = new URLSearchParams({language, collection:'Encyclopedia', limit:1})
const {proofs} = await get('https://fontproofing.com/api/v1/proofs?' + query)
if (!proofs.length) throw Error('No longer passage found for ' + language)
const proof = await get(proofs[0].apiUrl)
for (const key of ['title','text','credit','sourceUrl','rights','proofUrl','hellboxUrl']) console.log(proof[key]+'\n')
