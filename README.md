





# 现在时间是2026年9月8日17:19:08
### 继续更新hands_on_AI_Agent这个项目，目前我的愿景不变，还是希望能够在一个.py文件里面实现一个“五脏俱全”的Agent。当然了SOUL.md和.skill.md外挂是因为实战中也是需要“放在外面”的。今天我们继续尝试往里面增加RAG，让大模型能够读取一本pdf文件。



# 现在时间是2026年9月7日22:26:32
### 想给大家介绍一下hands_on_AI_Agent这个项目，这个项目一开始的时候主打的是在一个.py文件夹里面实现Agent1的各个部分，所以之前role:system，content：里面仅仅用少量的字符串来定义，SKILL的部分也没有，同时数据的话，一开始也是用一个名叫fake_db的字典弄几个数据作为数据库的替代。
- 但是今天升级了，首先是自己另开一个文件写了SOUL.md，然后通过在本.py文件里引用惊醒获取。第二点是使用了真实的Fred和Finnhub API来获取真实的美股数据，但是注意，目前我还没有弄数据库，把这些数据给存储起来。除此之外呢，还搞了一个`fundamental_analysis.skill.md`SKILL文件。然后也是将其和SOUL.md一同拼接到了role:system对应的content内容中。
- 因为我在`Untitled-1.py`文件中设置了把trace打印出来，方便我看的更清楚，这里给大家简单看一段
```
"usage": {
    "prompt_tokens": 287228,
    "completion_tokens": 10703,
    "total_tokens": 297931,
    "prompt_tokens_details": {
      "cached_tokens": 278784
    },
    "completion_tokens_details": {
      "reasoning_tokens": 6778
    },
    "prompt_cache_hit_tokens": 278784,
    "prompt_cache_miss_tokens": 8444
  },
  "system_fingerprint": "a26a7955944dc5c60445bff77fac9c8e"
}
```
- 目前做的这个东西还存在很多很多问题，但是我觉得算是人类的一小步，Rickkless的一大步，很多地方还很简陋，后续也会慢慢补充，缓存命中后续也会继续提升，加油~
