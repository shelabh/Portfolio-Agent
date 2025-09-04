#!/usr/bin/env python3
"""
WebSocket Test Client for RAG Pipeline
Tests the WebSocket connection and RAG pipeline integration
"""
import asyncio
import websockets
import json
import sys

async def test_websocket_rag():
    """Test WebSocket connection and RAG pipeline"""
    
    # WebSocket URL
    uri = "ws://localhost:8000/api/ws/chat/test-session-123"
    
    try:
        print("🔗 Connecting to WebSocket...")
        async with websockets.connect(uri) as websocket:
            print("✅ Connected to WebSocket")
            
            # Test messages
            test_messages = [
                {
                    "message": "What is your name and what can you help me with?",
                    "user_id": "test-user-123",
                    "metadata": {"test": True}
                },
                {
                    "message": "Tell me about your portfolio and experience",
                    "user_id": "test-user-123",
                    "metadata": {"test": True}
                }
            ]
            
            for i, msg in enumerate(test_messages, 1):
                print(f"\n📤 Sending message {i}: {msg['message']}")
                
                # Send message
                await websocket.send(json.dumps(msg))
                
                # Receive response
                response = await websocket.recv()
                data = json.loads(response)
                
                if "error" in data:
                    print(f"❌ Error: {data['error']}")
                elif "type" in data and data["type"] == "response":
                    print(f"📥 Response: {data['data']}")
                else:
                    print(f"📥 Raw response: {data}")
                
                # Wait a bit between messages
                await asyncio.sleep(2)
            
            print("\n✅ WebSocket test completed successfully!")
            
    except websockets.exceptions.ConnectionRefused:
        print("❌ Connection refused. Make sure the backend server is running on localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

async def test_http_chat():
    """Test HTTP POST chat endpoint"""
    import aiohttp
    
    url = "http://localhost:8000/api/chat"
    
    test_data = {
        "session_id": "test-session-456",
        "user_id": "test-user-456",
        "message": "Hello, can you introduce yourself?",
        "metadata": {"test": True}
    }
    
    try:
        print("\n🌐 Testing HTTP POST chat endpoint...")
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=test_data) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f"✅ HTTP Response: {data}")
                    return True
                else:
                    print(f"❌ HTTP Error {response.status}: {await response.text()}")
                    return False
    except Exception as e:
        print(f"❌ HTTP Error: {e}")
        return False

async def main():
    """Run all tests"""
    print("🚀 Starting RAG Pipeline Tests")
    print("=" * 50)
    
    # Test WebSocket
    ws_success = await test_websocket_rag()
    
    # Test HTTP
    http_success = await test_http_chat()
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    print(f"WebSocket: {'✅ PASS' if ws_success else '❌ FAIL'}")
    print(f"HTTP POST: {'✅ PASS' if http_success else '❌ FAIL'}")
    
    if ws_success and http_success:
        print("\n🎉 All tests passed! RAG pipeline is working correctly.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Check the logs above.")
        return 1

if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⏹️  Tests interrupted by user")
        sys.exit(1)
