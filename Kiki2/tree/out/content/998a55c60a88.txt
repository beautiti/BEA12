/* tomi1 c8_rupcheck.c (v2: lemmas that are unit at top level are propagated): independent DRUP checker (RUP only, deletions ignored).
   Ignoring deletions is sound: every kept clause is implied by the formula, so a lemma that is RUP
   w.r.t. a superset of implied clauses is still implied. Verifies the empty clause is derived.
   usage: c8_rupcheck formula.cnf proof.drat   exit 0 = VERIFIED UNSAT, 2 = FAIL */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int nv=0; static int **cl=NULL; static int *clen=NULL; static long ncl=0,capcl=0;
static int **wl; static int *wn,*wc; static signed char *val; static int *trail; static int tn=0;
#define IDX(l) ((l)>0?2*(l):2*(-(l))+1)
static void addw(int lit,int c){int i=IDX(lit); if(wn[i]==wc[i]){wc[i]=wc[i]?2*wc[i]:4; wl[i]=realloc(wl[i],wc[i]*sizeof(int));} wl[i][wn[i]++]=c;}
static int v(int l){int x=val[abs(l)]; return l>0?x:-x;}
static void set(int l){val[abs(l)]=l>0?1:-1; trail[tn++]=l;}
static int propagate(int qh){ /* returns 1 on conflict */
  while(qh<tn){int l=-trail[qh++]; int i=IDX(l); int j=0;
    for(int k=0;k<wn[i];k++){int c=wl[i][k]; int *C=cl[c]; int n=clen[c];
      if(C[0]==l){C[0]=C[1];C[1]=l;}
      if(v(C[0])==1){wl[i][j++]=c;continue;}
      int f=0; for(int m=2;m<n;m++) if(v(C[m])!=-1){C[1]=C[m];C[m]=l;addw(C[1],c);f=1;break;}
      if(f) continue;
      wl[i][j++]=c;
      if(v(C[0])==-1){for(k++;k<wn[i];k++) wl[i][j++]=wl[i][k]; wn[i]=j; return 1;}
      set(C[0]);
    }
    wn[i]=j;}
  return 0;}
static int *units=NULL; static long nun=0,capun=0; static int topconf=0;
static void addclause(int *L,int n){
  if(ncl==capcl){capcl=capcl?2*capcl:1024; cl=realloc(cl,capcl*sizeof(int*)); clen=realloc(clen,capcl*sizeof(int));}
  cl[ncl]=malloc((n>0?n:1)*sizeof(int)); memcpy(cl[ncl],L,n*sizeof(int)); clen[ncl]=n;
  if(n==0) topconf=1;
  else if(n==1){ if(nun==capun){capun=capun?2*capun:1024;units=realloc(units,capun*sizeof(int));} units[nun++]=ncl; }
  else {addw(cl[ncl][0],ncl); addw(cl[ncl][1],ncl);}
  ncl++;}
static int base; /* trail size after top-level units */
static int toplevel(){ for(long u=0;u<nun;u++){int l=cl[units[u]][0]; if(v(l)==-1) return 1; if(v(l)==0) set(l);} return propagate(0);}
static int readlits(FILE*f,int*buf,int*isdel,int*eof){int n=0,x,c; *isdel=0;
  while((c=fgetc(f))!=EOF){ if(c=='c'||c=='p'){while((c=fgetc(f))!=EOF&&c!='\n');continue;} if(c=='d'){*isdel=1;continue;} if(c==' '||c=='\n'||c=='\r'||c=='\t')continue; ungetc(c,f); break;}
  if(c==EOF){*eof=1;return 0;}
  while(fscanf(f,"%d",&x)==1){ if(x==0) return n; buf[n++]=x; if(abs(x)>nv){fprintf(stderr,"var out of range %d\n",x);exit(3);} }
  *eof=1; return n;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); char line[256]; long hdr=0;
  while(fgets(line,sizeof line,f)){ if(line[0]=='p'){sscanf(line,"p cnf %d %ld",&nv,&hdr);break;} }
  wl=calloc(2*nv+4,sizeof(int*)); wn=calloc(2*nv+4,sizeof(int)); wc=calloc(2*nv+4,sizeof(int));
  val=calloc(nv+2,1); trail=malloc((nv+2)*sizeof(int));
  int *buf=malloc((nv+2)*sizeof(int)); int del,eof=0; long orig=0;
  while(1){int n=readlits(f,buf,&del,&eof); if(eof&&n==0)break; addclause(buf,n); orig++; if(eof)break;}
  fclose(f); printf("original clauses read: %ld (header %ld)\n",orig,hdr);
  if(topconf||toplevel()){printf("VERIFIED: formula refuted at top level\n");return 0;}
  base=tn;
  FILE*p=fopen(argv[2],"r"); long checked=0,skipped=0; eof=0;
  while(1){int n=readlits(p,buf,&del,&eof); if(eof&&n==0&&!del)break;
    if(del){skipped++; if(eof)break; continue;}
    /* RUP check */
    int conf=0;
    for(int i=0;i<n;i++){int l=buf[i]; if(v(l)==1){conf=1;break;} if(v(l)==0) set(-l);}
    if(!conf) conf=propagate(base);
    while(tn>base) val[abs(trail[--tn])]=0;
    if(!conf){printf("FAIL: lemma %ld not RUP\n",checked);return 2;}
    checked++;
    if(n==0){printf("lemmas checked (RUP): %ld, deletions skipped: %ld\nVERIFIED: the empty clause is derived -> UNSATISFIABLE\n",checked,skipped);return 0;}
    /* order literals so that non-false (at top level) literals are watched; propagate top-level units */
    int nf=0; for(int i=0;i<n;i++) if(v(buf[i])!=-1){int t=buf[nf];buf[nf]=buf[i];buf[i]=t;nf++;}
    if(nf==0){printf("lemmas checked (RUP): %ld\nVERIFIED: lemma falsified at top level -> UNSATISFIABLE\n",checked);return 0;}
    addclause(buf,n);
    if(nf==1 && v(buf[0])==0){ int old=tn; set(buf[0]); if(propagate(old)){printf("lemmas checked (RUP): %ld\nVERIFIED: top-level conflict -> UNSATISFIABLE\n",checked);return 0;} base=tn; }
    if(eof)break;}
  printf("FAIL: empty clause not derived (lemmas checked %ld)\n",checked); return 2;}
