/* Independent forward RUP checker for a DIMACS CNF + DRAT proof (written for this session).
   Every added lemma must be RUP w.r.t. original clauses + earlier lemmas (unit propagation of its negation
   reaches a conflict). Deletions are ignored: this only keeps more clauses, so soundness is unaffected.
   RAT lemmas are NOT accepted (reported as failure). Success = the empty clause is derived.
   Usage: rupcheck formula.cnf proof.drat */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int *a; int n, cap; } vec;
static void push(vec *v, int x){ if(v->n==v->cap){ v->cap=v->cap?2*v->cap:4; v->a=realloc(v->a,sizeof(int)*v->cap);} v->a[v->n++]=x; }
static int nv; static signed char *val; static vec *W; static int **C; static int *Cn; static int nc=0, ccap=0;
static int *trail; static int tn=0, qh=0;
#define L(x) ((x)>0? 2*(x): 2*(-(x))+1)
#define NEG(l) ((l)^1)
static inline int lv(int l){ int v=val[l>>1]; return (l&1)? -v: v; }      /* 1 true, -1 false, 0 unassigned */
static inline void asg(int l){ val[l>>1]=(l&1)?-1:1; trail[tn++]=l; }
static int propagate(void){ /* returns 1 on conflict */
  while(qh<tn){ int p=trail[qh++]; int fl=NEG(p); vec *w=&W[fl]; int i=0,j=0;
    while(i<w->n){ int ci=w->a[i++]; int *c=C[ci];
      if(c[0]==fl){ c[0]=c[1]; c[1]=fl; }
      if(lv(c[0])==1){ w->a[j++]=ci; continue; }
      int k, found=0;
      for(k=2;k<Cn[ci];k++) if(lv(c[k])!=-1){ c[1]=c[k]; c[k]=fl; push(&W[c[1]],ci); found=1; break; }
      if(found) continue;
      w->a[j++]=ci;
      if(lv(c[0])==-1){ while(i<w->n) w->a[j++]=w->a[i++]; w->n=j; qh=tn; return 1; }
      asg(c[0]);
    }
    w->n=j; }
  return 0; }
static int topconf=0;
static void addclause(int *lits, int n){ /* add at top level */
  if(topconf) return;
  int nf=0, tr=0, i;
  for(i=0;i<n;i++){ int s=lv(lits[i]); if(s==1) tr=1; if(s!=-1) nf++; }
  if(n==0){ topconf=1; return; }
  if(nc==ccap){ ccap=ccap?2*ccap:1024; C=realloc(C,sizeof(int*)*ccap); Cn=realloc(Cn,sizeof(int)*ccap);} 
  int *c=malloc(sizeof(int)*n); memcpy(c,lits,sizeof(int)*n);
  /* move non-false literals to the front */
  int f=0; for(i=0;i<n;i++) if(lv(c[i])!=-1){ int t=c[f]; c[f]=c[i]; c[i]=t; f++; }
  C[nc]=c; Cn[nc]=n;
  if(n==1){ nc++; if(lv(c[0])==-1){ topconf=1; return;} if(lv(c[0])==0){ asg(c[0]); if(propagate()) topconf=1; } return; }
  push(&W[c[0]],nc); push(&W[c[1]],nc); nc++;
  if(tr) return;
  if(nf==0){ topconf=1; return; }
  if(nf==1){ asg(c[0]); if(propagate()) topconf=1; }
}
static int readclause(FILE *f, vec *out, int *isdel){ /* returns 0 on EOF */
  int x, ch; out->n=0; *isdel=0;
  for(;;){ ch=fgetc(f); if(ch==EOF) return 0;
    if(ch==' '||ch=='\n'||ch=='\r'||ch=='\t') continue;
    if(ch=='c'||ch=='p'){ while(ch!='\n'&&ch!=EOF) ch=fgetc(f); continue; }
    if(ch=='d'){ *isdel=1; continue; }
    ungetc(ch,f); break; }
  while(fscanf(f,"%d",&x)==1){ if(x==0) return 1; push(out,L(x)); }
  return 0; }
int main(int argc, char **argv){
  FILE *f=fopen(argv[1],"r"); char line[256]; int ncl;
  while(fgets(line,256,f)) if(line[0]=='p'){ sscanf(line,"p cnf %d %d",&nv,&ncl); break; }
  val=calloc(nv+1,1); W=calloc(2*nv+2,sizeof(vec)); trail=malloc(sizeof(int)*(nv+1));
  vec cl={0}; int del, orig=0;
  while(readclause(f,&cl,&del)){ addclause(cl.a,cl.n); orig++; }
  fclose(f);
  printf("original clauses read: %d (header %d), top-level conflict already: %d\n",orig,ncl,topconf);
  FILE *p=fopen(argv[2],"r"); long added=0, dels=0, checked=0;
  while(!topconf && readclause(p,&cl,&del)){
    if(del){ dels++; continue; }
    added++;
    int mark=tn, ok=0, i;
    for(i=0;i<cl.n;i++){ int s=lv(cl.a[i]); if(s==1){ ok=1; break; } if(s==0) asg(NEG(cl.a[i])); }
    if(!ok) ok=propagate();
    while(tn>mark){ int l=trail[--tn]; val[l>>1]=0; } qh=tn;
    if(!ok){ printf("FAIL: lemma %ld is not RUP (size %d)\n",added,cl.n); return 2; }
    checked++;
    addclause(cl.a,cl.n);
  }
  printf("lemmas checked (RUP): %ld, deletions skipped: %ld\n",checked,dels);
  if(topconf){ printf("VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE\n"); return 0; }
  printf("NOT VERIFIED: proof ended without deriving the empty clause\n"); return 1;
}
