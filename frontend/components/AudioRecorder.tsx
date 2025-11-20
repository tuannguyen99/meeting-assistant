"use client";

import React, { useState, useRef, useEffect } from 'react';
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Mic, Monitor, StopCircle, Upload } from 'lucide-react';
import axios from 'axios';
import { useRouter } from 'next/navigation';

export default function AudioRecorder() {
    const [isRecording, setIsRecording] = useState(false);
    const [recordingTime, setRecordingTime] = useState(0);
    const [uploading, setUploading] = useState(false);
    const mediaRecorderRef = useRef<MediaRecorder | null>(null);
    const chunksRef = useRef<Blob[]>([]);
    const timerRef = useRef<NodeJS.Timeout | null>(null);
    const router = useRouter();

    const startRecording = async () => {
        try {
            // 1. Get Microphone Audio
            const micStream = await navigator.mediaDevices.getUserMedia({ audio: true });
            
            // 2. Get System Audio (via Screen Share)
            // Note: User MUST select "Share System Audio" in the dialog
            const screenStream = await navigator.mediaDevices.getDisplayMedia({ 
                video: true, // Video is required to get system audio in most browsers
                audio: {
                    echoCancellation: false,
                    noiseSuppression: false,
                    autoGainControl: false,
                } 
            });

            // 3. Merge Streams
            const audioContext = new AudioContext();
            const dest = audioContext.createMediaStreamDestination();
            
            const micSource = audioContext.createMediaStreamSource(micStream);
            const sysSource = audioContext.createMediaStreamSource(screenStream);
            
            micSource.connect(dest);
            sysSource.connect(dest);

            // 4. Start Recording
            const combinedStream = dest.stream;
            const mediaRecorder = new MediaRecorder(combinedStream);
            mediaRecorderRef.current = mediaRecorder;
            chunksRef.current = [];

            mediaRecorder.ondataavailable = (e) => {
                if (e.data.size > 0) {
                    chunksRef.current.push(e.data);
                }
            };

            mediaRecorder.onstop = async () => {
                const blob = new Blob(chunksRef.current, { type: 'audio/webm' });
                await uploadAudio(blob);
                
                // Stop all tracks
                micStream.getTracks().forEach(track => track.stop());
                screenStream.getTracks().forEach(track => track.stop());
                combinedStream.getTracks().forEach(track => track.stop());
                audioContext.close();
            };

            mediaRecorder.start();
            setIsRecording(true);
            
            // Start Timer
            timerRef.current = setInterval(() => {
                setRecordingTime(prev => prev + 1);
            }, 1000);

        } catch (err) {
            console.error("Error starting recording:", err);
            alert("Failed to start recording. Please ensure you grant permissions and select 'System Audio' in the screen share dialog.");
        }
    };

    const stopRecording = () => {
        if (mediaRecorderRef.current && isRecording) {
            mediaRecorderRef.current.stop();
            setIsRecording(false);
            if (timerRef.current) {
                clearInterval(timerRef.current);
            }
        }
    };

    const uploadAudio = async (blob: Blob) => {
        setUploading(true);
        const formData = new FormData();
        formData.append('file', blob, 'recording.webm');

        try {
            const response = await axios.post('http://localhost:8000/api/recording/upload', formData, {
                headers: { 'Content-Type': 'multipart/form-data' }
            });
            
            const fileId = response.data.id;
            // Trigger processing
            await axios.post(`http://localhost:8000/api/minutes/process/${fileId}`);
            
            // Redirect to minutes page (or list)
            // For now, just alert
            alert("Recording uploaded and processing started!");
            router.push('/');
            
        } catch (error) {
            console.error("Upload failed:", error);
            alert("Failed to upload recording.");
        } finally {
            setUploading(false);
        }
    };

    const formatTime = (seconds: number) => {
        const mins = Math.floor(seconds / 60);
        const secs = seconds % 60;
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    };

    return (
        <Card className="w-full max-w-md mx-auto mt-10">
            <CardHeader>
                <CardTitle className="text-center">New Meeting Recording</CardTitle>
            </CardHeader>
            <CardContent className="flex flex-col items-center gap-6">
                <div className="text-4xl font-mono font-bold">
                    {formatTime(recordingTime)}
                </div>

                {uploading ? (
                    <div className="w-full text-center">
                        <p className="mb-2">Uploading & Processing...</p>
                        <Progress value={50} className="w-full" />
                    </div>
                ) : (
                    <div className="flex gap-4">
                        {!isRecording ? (
                            <Button onClick={startRecording} size="lg" className="bg-red-600 hover:bg-red-700">
                                <Mic className="mr-2 h-5 w-5" /> Start Recording
                            </Button>
                        ) : (
                            <Button onClick={stopRecording} size="lg" variant="destructive">
                                <StopCircle className="mr-2 h-5 w-5" /> Stop Recording
                            </Button>
                        )}
                    </div>
                )}
                
                <div className="text-sm text-muted-foreground text-center">
                    <p className="flex items-center justify-center gap-1">
                        <Monitor className="h-4 w-4" /> 
                        Note: Select "System Audio" in the popup
                    </p>
                </div>
            </CardContent>
        </Card>
    );
}
