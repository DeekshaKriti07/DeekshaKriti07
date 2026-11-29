"""Fetches real GitHub data for the profile and regenerates assets/stats.svg and assets/activity-map.svg."""
import json, os, sys, urllib.request, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
LOGIN = os.environ.get('PROFILE_LOGIN', 'Deekshakriti07')
TOKEN = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
Q = """query($login:String!){user(login:$login){followers{totalCount}
 repositories(ownerAffiliations:OWNER,isFork:false,first:100){totalCount nodes{stargazerCount languages(first:6,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
 contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions
  contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}"""
def gql():
    req = urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query': Q, 'variables': {'login': LOGIN}}).encode(),
        headers={'Authorization': f'bearer {TOKEN}', 'Content-Type': 'application/json', 'User-Agent': 'profile-updater'})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    if 'errors' in r: raise SystemExit(r['errors'])
    return r['data']['user']
def streaks(days):
    longest = cur = 0
    for c in days:
        cur = cur + 1 if c > 0 else 0; longest = max(longest, cur)
    return longest, cur
def streaks_tail(days):
    cur = 0
    for c in reversed(days):
        if c > 0: cur += 1
        else: break
    return cur
def main():
    if not TOKEN: raise SystemExit('Set GITHUB_TOKEN')
    u = gql(); cc = u['contributionsCollection']; cal = cc['contributionCalendar']
    weeks = [[d['contributionCount'] for d in w['contributionDays']] for w in cal['weeks']]
    for w in weeks:
        while len(w) < 7: w.append(0)
    weeks = weeks[-53:]
    flat = [c for w in weeks for c in w]
    longest, _ = streaks(flat); cur = streaks_tail(flat if flat[-1] > 0 else flat[:-1])
    langs = {}; stars = 0
    for r in u['repositories']['nodes']:
        stars += r['stargazerCount']
        for e in r['languages']['edges']: langs[e['node']['name']] = langs.get(e['node']['name'], 0) + e['size']
    top = sorted(langs.items(), key=lambda x: -x[1])[:5] or [('No code yet', 1)]
    data = dict(sample=False, weeks=weeks, total=cal['totalContributions'], longest=longest, current=cur,
        commits=cc['totalCommitContributions'], prs=cc['totalPullRequestContributions'], issues=cc['totalIssueContributions'],
        stars=stars, repos=u['repositories']['totalCount'], followers=u['followers']['totalCount'], langs=top)
    render.write_all(data, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'))
    print('updated', datetime.date.today(), data['total'], 'contributions')
if __name__ == '__main__': main()
