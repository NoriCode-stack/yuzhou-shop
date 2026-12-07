package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.ServiceMessage;
import com.yuzhou.service.ServiceChatService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Tag(name = "在线客服", description = "用户咨询与历史消息")
@RestController
@RequestMapping("/api/service")
@RequiredArgsConstructor
public class ServiceController extends BaseController {

    private final ServiceChatService serviceChatService;

    @Operation(summary = "向客服发送咨询")
    @PostMapping("/messages")
    public R<ServiceMessage> send(@RequestHeader(value = "Authorization", required = false) String token,
                                  @RequestBody Map<String, String> body) {
        return R.ok("已发送", serviceChatService.sendByUser(currentUserId(token), body.get("content")));
    }

    @Operation(summary = "查看与客服的会话记录")
    @GetMapping("/messages")
    public R<List<ServiceMessage>> messages(@RequestHeader(value = "Authorization", required = false) String token) {
        return R.ok(serviceChatService.listForUser(currentUserId(token)));
    }
}
