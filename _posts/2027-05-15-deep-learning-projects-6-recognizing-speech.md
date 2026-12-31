---
title: 'Deep Learning Projects (6/13): Recognizing Speech'
date: 2027-05-15 05:55:01 +1200
categories: [AI]
tags: [Deep Learning, Speech Recognition, Machine Learning Projects]
---

Speech recognition is not just a matter of producing plausible words. A recognizer can sound confident while changing what a person said. Here, a pretrained Whisper model transcribes four short audiobook excerpts, first as provided and then mixed with strong artificial noise. The purpose is to inspect a small pipeline and its errors, not to measure production accuracy.

![Word error rates on four selected LibriSpeech clips]({{ '/assets/pic/deep-learning-projects/part-06-wer.png' | relative_url }})

*Figure 1. Word-weighted scores for the same four excerpts in each condition. The empty baseline always predicts no words; it is a floor, not a competitive recognizer. The noise condition uses Gaussian white noise at a target −5 dB signal-to-noise ratio.*

## From a waveform to words

An audio file is a sequence of samples. A speech recognizer maps a representation of that signal to a sequence of tokens. Whisper is a pretrained encoder–decoder model; this experiment uses the multilingual **small** checkpoint with English specified, on CPU, without training or fine-tuning. The reference text is loaded for scoring, but is not supplied as a prompt to the model. Transcription occurs locally; this experiment did not use a microphone or upload the recordings.

The excerpts come from [LibriSpeech](https://openslr.org/12), a corpus of LibriVox audiobook speech prepared by Vassil Panayotov with assistance from Daniel Povey. The corpus page identifies its licence as [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The four clips represent two speakers and two chapters: two `test-clean` clips from speaker 6930 and two `test-other` clips from speaker 7902. The terms “clean” and “other” are corpus split names, not an assurance that every recording is acoustically clean. These clips are too few and too related to support a general comparison between groups.

The WAVs and manifest were taken from a pinned [audio.cpp sample repository](https://github.com/njetty/audio.cpp/tree/bea21e9ac4c27e2d0954dd93aec1b8eea069a6e9/assets/asr_validation/librispeech). To check the chain, the four corresponding FLACs and chapter transcripts were also extracted from the official LibriSpeech test archives. Decoded PCM matched each sample WAV byte-for-byte; the four reference texts matched the official transcripts. This validates the sample-to-corpus match, not independent consent or every possible downstream right.

For the second condition, a deterministic random generator adds white noise at −5 dB relative to each complete clip, including pauses. The code permits scaling to avoid clipping, but all four recorded gains were 1.0: no scaling was applied in this run. The noisy mixtures were quantized and saved as 16-bit WAV. This intentionally severe synthetic condition does not simulate a particular office, car, or microphone. The noise seeds and file hashes are saved.

## Counting errors

Word error rate (WER) counts substitutions, deletions and insertions against a reference:

```text
WER = (substitutions + deletions + insertions) / reference words
```

The score lowercases text and extracts ASCII words, digits and internal apostrophes; it ignores punctuation but does not expand contractions or numbers. This matters: “I am” and “I'm” count as different token sequences even when a listener might regard them as equivalent. The reported totals pool errors and reference words across clips, rather than averaging clip percentages.

| Condition | Whisper errors / words | Whisper WER | Empty baseline WER |
|---|---:|---:|---:|
| Original LibriSpeech audio | 3 / 69 | 4.3% | 100% |
| Added white noise, −5 dB | 26 / 69 | 37.7% | 100% |

For the original audio, the three edits comprise two substitutions and one deletion; the “I am” versus “I'm” difference accounts for two of them under this scorer. For the noisy condition, there are 19 substitutions, five deletions and two insertions. WER can exceed 100% if insertions are numerous. A low score is not a guarantee of correct names, negations, or other consequential details.

## Inspect the output

For one excerpt, the reference is “Concord returned to its place amidst the tents.” The model's original-audio output matches those words after normalization. With noise, it outputs “The Concorde returns to its place and wins the test.” That is a plausible-sounding sentence with several changes in meaning. A second original-audio prediction says “voted” where the reference says “forwarded.” Both the full predictions and deterministic edit alignments are retained in `results/run.json`.

**Audio warning: the white noise is loud. Lower playback volume before playing the video or noisy clip.**

<video controls preload="metadata">
  <source src="{{ '/assets/video/deep-learning-projects/part-06-saved-inference.mp4' | relative_url }}" type="video/mp4">
</video>

*Video: Program-rendered slides of saved inference, not live inference or a desktop recording. Audio: LibriSpeech, prepared by Vassil Panayotov with assistance from Daniel Povey, [OpenSLR](https://openslr.org/12), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Clip 6930-75918-0000: FLAC converted to WAV; no scaling, white noise added only to the second clip, then lossy AAC encoding; video encoded as H.264.*

<audio controls preload="none"><source src="{{ '/assets/audio/deep-learning-projects/part-06-original.wav' | relative_url }}" type="audio/wav"></audio>

*Original excerpt, clip 6930-75918-0000: LibriSpeech, prepared by Vassil Panayotov with assistance from Daniel Povey; [OpenSLR](https://openslr.org/12), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Converted from FLAC to WAV; no added noise or scaling. [Standalone attribution notice]({{ '/assets/audio/deep-learning-projects/part-06-original.wav.license.txt' | relative_url }}).*

<audio controls preload="none"><source src="{{ '/assets/audio/deep-learning-projects/part-06-noisy.wav' | relative_url }}" type="audio/wav"></audio>

*Loud noise version of the same excerpt: LibriSpeech, prepared by Vassil Panayotov with assistance from Daniel Povey; [OpenSLR](https://openslr.org/12), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Converted from FLAC to WAV; Gaussian white noise added at target −5 dB SNR; no scaling. [Standalone attribution notice]({{ '/assets/audio/deep-learning-projects/part-06-noisy.wav.license.txt' | relative_url }}).*

## Reproduction and limits

The [downloadable project bundle]({{ '/assets/projects/deep-learning-projects/part-06-speech-bundle.zip' | relative_url }}) includes data, source, licences, saved results, tests and a README. The project README records local commands, the checkpoint digest, source URLs, media generation and tests. The checkpoint is not redistributed with the project. On this machine the eight transcription calls covered 44.67 seconds of audio and took 18.02 seconds in total, including audio reading inside transcription, preprocessing and decoding, but excluding model loading (1.66 seconds), noise generation and scoring; timing depends on hardware, software and decoding settings. A recorded test suite checks the official-to-sample PCM and transcripts, PCM hashes, the post-quantization noise ratio, and score calculations. A clean software installation was not tested.

This is four excerpts from two audiobook readers, not a representative sample of accents, spontaneous speech, children, languages, recording conditions or users. The reference texts were available during evaluation; the run was not blinded. Possible overlap with the pretrained model's training data is unknown. The clips share speakers and chapters, so they are not independent population samples. No confidence interval or deployment claim follows from these numbers.

These are public dataset recordings, not a licence to record or transcribe arbitrary conversations. Dataset licensing does not by itself establish the individual reader's consent for every use or settle privacy, publicity and other rights; those require case-specific review. Use consented, appropriately licensed data and human review before consequential deployment.

## Attribution and sources

- LibriSpeech ASR corpus, prepared by **Vassil Panayotov** with assistance from **Daniel Povey**, [OpenSLR SLR12](https://openslr.org/12), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source recordings are segmented LibriVox audiobook speech. The sample repository converted the excerpts to WAV; this experiment added noise without scaling in the recorded run. The video additionally encodes the audio as AAC.
- [Pinned audio.cpp LibriSpeech samples and manifest](https://github.com/njetty/audio.cpp/tree/bea21e9ac4c27e2d0954dd93aec1b8eea069a6e9/assets/asr_validation/librispeech); individual source URLs, clip IDs and hashes are in the bundle README and manifest.
- [OpenAI Whisper](https://github.com/openai/whisper), including model and code licence; local checkpoint digest and inference settings are recorded in the project.
