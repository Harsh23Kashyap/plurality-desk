# SPDX-License-Identifier: GPL-3.0-only
# Unmodified votefunc excerpt from ProofCoop’s released proverbot9001 artifact.
# Original source: src/search_strategies.py lines 1345–1407.
# See NOTICE.md for archive and function SHA-256 identifiers.
from collections import Counter
import random
import time
from collections import namedtuple
Prediction = namedtuple('Prediction', 'prediction certainty no_softmax_certainty')
def truncate_tactic_context(context, max_length):
    return context

def votefunc(args, fullcontext, coq, predictor_list):
    predictions_lists = []
    tactics_lists = []
    i = 0
    random.shuffle(predictor_list)
    thecontext = truncate_tactic_context(fullcontext.as_tcontext(), args.max_term_length)
    blacklist=args.blacklisted_tactics
    for predictor in predictor_list:
        args.no_goal_head = predictor.training_args.no_goal_head
        predictions = predictor.predictKTactics(args,
            thecontext,
            args.max_attempts,
            blacklist)
        predictions_lists.append(predictions)

    after_preds = time.time()

    before_vote = time.time()
    predictions = []
    for attempt in range(args.max_attempts):
        top_tactics = tuple([plist[0].prediction for plist in predictions_lists])
        mostcommon = Counter(top_tactics).most_common()
        assert len(mostcommon) > 0
        if len(mostcommon) == 1 :
            # no tie 
            voted_tactic = mostcommon[0][0]
        elif mostcommon[1][1] < mostcommon[0][1]: 
            # no tie 
            voted_tactic = mostcommon[0][0]
        else: 
            # tie 
            subset_mostcommon = [mostcommon[0][0]]
            for i in range(len(mostcommon) - 1):
                if mostcommon[i][1] == mostcommon[i+1][1]:
                    subset_mostcommon.append(mostcommon[i+1][0])
            # check for certainty
            max_certainty = 0.00
            voted_tactic = None
            for tactic in subset_mostcommon:
                for plist in predictions_lists: 
                    if tactic == plist[0].prediction:
                        if plist[0].no_softmax_certainty >= max_certainty:
                            max_certainty = plist[0].no_softmax_certainty
                            voted_tactic = tactic
            assert voted_tactic is not None
        
        predictions.append(Prediction(voted_tactic, 1.0, 1.0))
        for i in range(len(predictions_lists)):
            l = 0
            while l < len(predictions_lists[i]):
                if voted_tactic == predictions_lists[i][l].prediction:
                    if l == 0: 
                        predictions_lists[i] = predictions_lists[i][1:]
                    elif l == (len(predictions_lists[i]) - 1):
                        predictions_lists[i] = predictions_lists[i][0:-1]
                    else:
                        predictions_lists[i] = predictions_lists[i][0:l] + predictions_lists[i][(l+1):]
                    l = l + 1
                l = l + 1

    after_vote = time.time()

    return predictions
