"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { useState, useEffect } from "react";
import axios from "axios";

export default function ConfigPage() {
    const [userConfig, setUserConfig] = useState({
        prompts: { summary: "" },
        webhooks: [],
        emails: []
    });
    const [adminConfig, setAdminConfig] = useState({
        whisper_model: "tiny",
        ollama_model: "llama3:8b"
    });

    useEffect(() => {
        const fetchData = async () => {
            try {
                const userRes = await axios.get("http://localhost:8000/api/config/user");
                setUserConfig(userRes.data);
                const adminRes = await axios.get("http://localhost:8000/api/config/admin");
                setAdminConfig(adminRes.data);
            } catch (err) {
                console.error("Failed to fetch config", err);
            }
        };
        fetchData();
    }, []);

    const handleUserSave = async () => {
        try {
            await axios.post("http://localhost:8000/api/config/user", userConfig);
            alert("User settings saved!");
        } catch (err) {
            alert("Failed to save user settings");
        }
    };

    const handleAdminSave = async () => {
        try {
            await axios.post("http://localhost:8000/api/config/admin", adminConfig);
            alert("Admin settings saved!");
        } catch (err) {
            alert("Failed to save admin settings");
        }
    };

    return (
        <div className="container mx-auto py-10 px-4 max-w-2xl">
            <h1 className="text-3xl font-bold mb-8 text-center">Configuration</h1>

            <Card className="mb-8">
                <CardHeader>
                    <CardTitle>User Settings</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div className="space-y-2">
                        <Label>Custom Summary Prompt</Label>
                        <Textarea
                            value={userConfig.prompts.summary}
                            onChange={(e) => setUserConfig({ ...userConfig, prompts: { ...userConfig.prompts, summary: e.target.value } })}
                            rows={4}
                        />
                    </div>
                    <Button onClick={handleUserSave}>Save User Settings</Button>
                </CardContent>
            </Card>

            <Card>
                <CardHeader>
                    <CardTitle>Admin Settings</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div className="space-y-2">
                        <Label>Whisper Model</Label>
                        <Input
                            value={adminConfig.whisper_model}
                            onChange={(e) => setAdminConfig({ ...adminConfig, whisper_model: e.target.value })}
                        />
                    </div>
                    <div className="space-y-2">
                        <Label>Ollama Model</Label>
                        <Input
                            value={adminConfig.ollama_model}
                            onChange={(e) => setAdminConfig({ ...adminConfig, ollama_model: e.target.value })}
                        />
                    </div>
                    <Button onClick={handleAdminSave} variant="secondary">Save Admin Settings</Button>
                </CardContent>
            </Card>
        </div>
    );
}
