from trace_algebra import summarize, combine, answer, TraceIndex
K=31; rule=(1,1,True,True)
a=b'PN';b=b'EC';joined=combine(summarize(a,K),summarize(b,K),K)
print('Summary of PN + EC:',joined,answer(joined,rule,K))
x=TraceIndex(a+b,K,block=2)
print('Before edit:',answer(x.summary(),rule,K))
x.update(0,b'S')
print('After replacing P with S:',answer(x.summary(),rule,K))
