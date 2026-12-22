"""Refresh the contribution numbers in data.json from GitHub. Needs GITHUB_TOKEN."""
import json,os,sys,urllib.request
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data.json')
USER=os.environ.get('GITHUB_REPOSITORY_OWNER') or 'dajayape'
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()

def summarize(weeks):
    days=[d for w in weeks for d in w]; months={}; run=longest=0
    for date,n in days:
        months[date[:7]]=months.get(date[:7],0)+n
        run=run+1 if n else 0; longest=max(longest,run)
    # a day that has no contributions yet does not end the streak until it is over
    past=days[:-1] if days[-1][1]==0 else days; current=0
    for _,n in reversed(past):
        if not n: break
        current+=1
    return dict(months=[[MON[int(k[5:])-1],v] for k,v in sorted(months.items())[-12:]],total=sum(n for _,n in days),
                current=current,longest=longest,as_of=days[-1][0],weeks=weeks)

def fetch():
    q='query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':{'u':USER}}).encode(),
        {'Authorization':'bearer '+os.environ['GITHUB_TOKEN'],'Content-Type':'application/json','User-Agent':'profile-readme'})
    r=json.load(urllib.request.urlopen(req,timeout=30))
    if r.get('errors'): sys.exit(f"GitHub API error: {r['errors']}")
    cal=r['data']['user']['contributionsCollection']['contributionCalendar']
    return [[[d['date'],d['contributionCount']] for d in w['contributionDays']] for w in cal['weeks']]

if __name__=='__main__':
    old=json.load(open(F)); new=summarize(fetch())
    if new['total']<old['total']*.2 and '--force' not in sys.argv:
        sys.exit(f"Refusing to update: total fell from {old['total']} to {new['total']}. "
                 'Turn on "Include private contributions on my profile" on GitHub, or run with --force.')
    json.dump({**old,**new},open(F,'w'),separators=(',',':'))
    print(f"{new['as_of']}: {new['total']} contributions, streak {new['current']}, longest {new['longest']}")
