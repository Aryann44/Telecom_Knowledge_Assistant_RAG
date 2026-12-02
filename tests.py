from app.rag import chunk_document, retrieve

def test_chunking():
    chunks=chunk_document('a '*2000,'sample.md',chunk_size=200,overlap=40)
    assert len(chunks)>1

def test_retrieval():
    docs=[{'source':'wifi.md','text':'Wi-Fi interference and wireless coverage may cause slow internet.'},
          {'source':'fiber.md','text':'Optical fiber access networks connect subscribers.'}]
    result=retrieve('wireless coverage slow internet',docs)
    assert result and result[0]['source']=='wifi.md'

if __name__=='__main__':
    test_chunking();test_retrieval();print('2 basic tests passed')
