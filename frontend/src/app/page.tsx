"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Select } from "@/components/ui/select";
import { Textarea } from "@/components/ui/textarea";  // Fixed Import
import { Card, CardContent, CardHeader, CardTitle, CardDescription, CardFooter } from "@/components/ui/card";
import { Label } from "@/components/ui/label";
import { Loader2, Send, Languages, BarChart3, Globe, Sparkles, ArrowRight } from "lucide-react";
import dynamic from "next/dynamic";

// Dynamic import for 3D background to avoid SSR issues
const NetworkBackground = dynamic(() => import("@/components/3d/NetworkBackground"), { ssr: false });

interface GenerationResponse {
    content: string;
    metadata: any;
}

interface AnalysisResponse {
    engagement_score: number;
    breakdown: {
        hashtag_score: number;
        length_score: number;
        sentiment_score: number;
    };
    sentiment: string;
    safety_check: boolean;
}

export default function Home() {
    const [topic, setTopic] = useState("");
    const [platform, setPlatform] = useState("Instagram");
    const [persona, setPersona] = useState("Tier2 Youth");
    const [language, setLanguage] = useState("Hinglish");

    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<GenerationResponse | null>(null);
    const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);

    const [translationLanguage, setTranslationLanguage] = useState("Tamil");
    const [translatedContent, setTranslatedContent] = useState("");
    const [isTranslating, setIsTranslating] = useState(false);
    const [isCulturalAdaptation, setIsCulturalAdaptation] = useState(false);

    const handleGenerate = async () => {
        if (!topic) return;
        setLoading(true);
        setResult(null);
        setAnalysis(null);
        setTranslatedContent(""); // Reset translation on new generation

        try {
            // 1. Generate Content
            const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
            const genRes = await fetch(`${apiUrl}/api/v1/generate`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ topic, platform, persona, language }),
            });

            if (!genRes.ok) throw new Error("Generation Failed");
            const genData = await genRes.json();
            setResult(genData);

            // 2. Analyze Content
            const analyzeRes = await fetch(`${apiUrl}/api/v1/analyze`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ content: genData.content, platform }),
            });

            if (analyzeRes.ok) {
                const analyzeData = await analyzeRes.json();
                setAnalysis(analyzeData);
            }

        } catch (error) {
            console.error(error);
            alert("Something went wrong. Please check backend connection.");
        } finally {
            setLoading(false);
        }
    };

    const handleTranslate = async () => {
        if (!result?.content) return;
        setIsTranslating(true);
        setTranslatedContent("");

        try {
            const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
            const res = await fetch(`${apiUrl}/api/v1/translate`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    content: result.content,
                    target_language: translationLanguage,
                    culturally_adapted: isCulturalAdaptation
                }),
            });

            if (!res.ok) throw new Error("Translation Failed");
            const data = await res.json();
            setTranslatedContent(data.translated_content);
        } catch (error) {
            console.error(error);
            alert("Translation failed. Please try again.");
        } finally {
            setIsTranslating(false);
        }
    };

    return (
        <main className="flex min-h-screen flex-col items-center p-4 md:p-24 relative overflow-hidden">
            <NetworkBackground />

            <div className="z-10 w-full max-w-5xl items-center justify-between font-mono text-sm lg:flex mb-12">
                <div className="fixed left-0 top-0 flex w-full justify-center border-b border-gray-300 bg-gradient-to-b from-zinc-200 pb-6 pt-8 backdrop-blur-2xl dark:border-neutral-800 dark:bg-zinc-800/30 dark:from-inherit lg:static lg:w-auto lg:rounded-xl lg:border lg:bg-gray-200 lg:p-4 lg:dark:bg-zinc-800/30">
                    <Globe className="mr-2 h-6 w-6 text-blue-500" />
                    <code className="font-bold text-lg">Bharat Content AI</code>
                </div>
                <div className="fixed bottom-0 left-0 flex h-48 w-full items-end justify-center bg-gradient-to-t from-white via-white dark:from-black dark:via-black lg:static lg:h-auto lg:w-auto lg:bg-none">
                    <div className="flex place-items-center gap-2 p-8 lg:p-0">
                        <span className="text-xs text-muted-foreground">Powered by AWS Bedrock</span>
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 w-full z-10 max-w-6xl">
                {/* LEFT: INPUT FORM */}
                <Card className="bg-black/40 backdrop-blur-md border-slate-800 text-slate-100">
                    <CardHeader>
                        <CardTitle className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-emerald-400 text-transparent bg-clip-text">
                            Content Studio
                        </CardTitle>
                        <CardDescription>
                            Generate viral content tailored for India using AI.
                        </CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-4">
                        <div className="space-y-2">
                            <Label>Topic / Idea</Label>
                            <Input
                                placeholder="e.g. New EV Scooter Launch"
                                value={topic}
                                onChange={(e) => setTopic(e.target.value)}
                                className="bg-slate-900/50 border-slate-700"
                            />
                        </div>

                        <div className="grid grid-cols-2 gap-4">
                            <div className="space-y-2">
                                <Label>Platform</Label>
                                <Select value={platform} onChange={(e) => setPlatform(e.target.value)} className="bg-slate-900/50 border-slate-700">
                                    <option value="Instagram">Instagram</option>
                                    <option value="Twitter">Twitter / X</option>
                                    <option value="LinkedIn">LinkedIn</option>
                                </Select>
                            </div>
                            <div className="space-y-2">
                                <Label>Language</Label>
                                <Select value={language} onChange={(e: any) => setLanguage(e.target.value)} className="bg-slate-900/50 border-slate-700">
                                    <option value="Hinglish">Hinglish</option>
                                    <option value="Hindi">Hindi (Pure)</option>
                                    <option value="English">English</option>
                                    <option value="Tamil">Tamil</option>
                                </Select>
                            </div>
                        </div>

                        <div className="space-y-2">
                            <Label>Target Persona</Label>
                            <Select value={persona} onChange={(e) => setPersona(e.target.value)} className="bg-slate-900/50 border-slate-700">
                                <option value="Tier2 Youth">Tier 2 Youth (Casual)</option>
                                <option value="Corporate Professional">Corporate Professional</option>
                                <option value="Home Maker">Home Maker</option>
                            </Select>
                        </div>
                    </CardContent>
                    <CardFooter>
                        <Button
                            className="w-full bg-blue-600 hover:bg-blue-500 text-white font-bold py-6"
                            onClick={handleGenerate}
                            disabled={loading}
                        >
                            {loading ? <Loader2 className="mr-2 h-4 w-4 animate-spin" /> : <Sparkles className="mr-2 h-4 w-4" />}
                            {loading ? "Generating Magic..." : "Generate Content"}
                        </Button>
                    </CardFooter>
                </Card>

                {/* RIGHT: OUTPUT DISPLAY */}
                <div className="space-y-6">
                    {/* GENERATED CONTENT */}
                    <Card className="bg-black/40 backdrop-blur-md border-slate-800 text-slate-100 min-h-[300px]">
                        <CardHeader>
                            <CardTitle className="flex items-center gap-2">
                                <Send className="h-5 w-5 text-emerald-400" />
                                Generated Result
                            </CardTitle>
                        </CardHeader>
                        <CardContent>
                            {result ? (
                                <div className="prose prose-invert max-w-none">
                                    <p className="whitespace-pre-wrap text-lg leading-relaxed">{result.content}</p>
                                </div>
                            ) : (
                                <div className="flex h-40 items-center justify-center text-slate-500">
                                    <p>Content will appear here...</p>
                                </div>
                            )}
                        </CardContent>
                    </Card>

                    {/* TRANSLATION STUDIO */}
                    {result && (
                        <Card className="bg-black/40 backdrop-blur-md border-slate-800 text-slate-100 animate-in fade-in slide-in-from-bottom-8 duration-700">
                            <CardHeader>
                                <CardTitle className="flex items-center gap-2 text-xl">
                                    <Languages className="h-5 w-5 text-orange-400" />
                                    Translation Studio
                                </CardTitle>
                                <CardDescription>Translate and adapt for Bharat.</CardDescription>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="flex flex-col md:flex-row gap-4">
                                    <div className="flex-1 space-y-2">
                                        <Label>Target Language</Label>
                                        <Select
                                            value={translationLanguage}
                                            onChange={(e: any) => setTranslationLanguage(e.target.value)}
                                            className="bg-slate-900/50 border-slate-700"
                                        >
                                            <option value="Hindi">Hindi</option>
                                            <option value="Tamil">Tamil</option>
                                            <option value="Telugu">Telugu</option>
                                            <option value="Kannada">Kannada</option>
                                            <option value="Malayalam">Malayalam</option>
                                            <option value="Marathi">Marathi</option>
                                            <option value="Bengali">Bengali</option>
                                            <option value="Punjabi">Punjabi</option>
                                            <option value="Gujarati">Gujarati</option>
                                        </Select>
                                    </div>
                                    <div className="flex items-center space-x-2 pt-8">
                                        <input
                                            type="checkbox"
                                            id="culturalAdpat"
                                            checked={isCulturalAdaptation}
                                            onChange={(e) => setIsCulturalAdaptation(e.target.checked)}
                                            className="h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                                        />
                                        <label htmlFor="culturalAdpat" className="text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70">
                                            Adapt Culturally (Bharat Mode 🇮🇳)
                                        </label>
                                    </div>
                                </div>

                                <Button
                                    onClick={handleTranslate}
                                    disabled={isTranslating}
                                    className="w-full bg-orange-600 hover:bg-orange-500 text-white"
                                >
                                    {isTranslating ? <Loader2 className="mr-2 h-4 w-4 animate-spin" /> : <ArrowRight className="mr-2 h-4 w-4" />}
                                    {isTranslating ? "Translating..." : "Translate Content"}
                                </Button>

                                {translatedContent && (
                                    <div className="mt-4 p-4 rounded-lg bg-slate-800/50 border border-slate-700">
                                        <h4 className="text-sm font-semibold text-slate-400 mb-2">Translated Output ({translationLanguage})</h4>
                                        <p className="whitespace-pre-wrap text-lg leading-relaxed">{translatedContent}</p>
                                    </div>
                                )}
                            </CardContent>
                        </Card>
                    )}

                    {/* ANALYTICS */}
                    {analysis && (
                        <Card className="bg-black/60 backdrop-blur-xl border-slate-700 text-slate-100 animate-in fade-in slide-in-from-bottom-4 duration-700">
                            <CardHeader className="pb-2">
                                <CardTitle className="text-lg flex items-center gap-2">
                                    <BarChart3 className="h-5 w-5 text-purple-400" />
                                    AI Prediction
                                </CardTitle>
                            </CardHeader>
                            <CardContent>
                                <div className="grid grid-cols-2 gap-4">
                                    <div className="p-4 rounded-lg bg-slate-800/50 border border-slate-700 flex flex-col items-center justify-center">
                                        <span className="text-sm text-slate-400">Engagement Score</span>
                                        <span className={`text-4xl font-bold ${analysis.engagement_score > 80 ? 'text-green-400' : 'text-yellow-400'}`}>
                                            {analysis.engagement_score}
                                        </span>
                                    </div>
                                    <div className="p-4 rounded-lg bg-slate-800/50 border border-slate-700 flex flex-col items-center justify-center">
                                        <span className="text-sm text-slate-400">Sentiment</span>
                                        <span className="text-2xl font-bold text-blue-300">
                                            {analysis.sentiment}
                                        </span>
                                    </div>
                                </div>
                            </CardContent>
                        </Card>
                    )}
                </div>
            </div>
        </main>
    );
}
