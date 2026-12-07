package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.User;
import com.yuzhou.service.UserService;
import com.yuzhou.service.dto.LoginDTO;
import com.yuzhou.service.dto.RegisterDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@Tag(name = "认证", description = "注册、登录、当前用户")
@RestController
@RequestMapping("/api/auth")
@RequiredArgsConstructor
public class AuthController extends BaseController {

    private final UserService userService;

    @Operation(summary = "用户注册")
    @PostMapping("/register")
    public R<Map<String, Object>> register(@RequestBody @Valid RegisterDTO dto) {
        return R.ok("注册成功", userService.register(dto));
    }

    @Operation(summary = "用户登录")
    @PostMapping("/login")
    public R<Map<String, Object>> login(@RequestBody @Valid LoginDTO dto) {
        return R.ok("登录成功", userService.login(dto));
    }

    @Operation(summary = "获取当前登录用户")
    @GetMapping("/me")
    public R<User> me(@RequestHeader(value = "Authorization", required = false) String token) {
        return R.ok(userService.getById(currentUserId(token)));
    }

    @Operation(summary = "退出登录")
    @PostMapping("/logout")
    public R<Void> logout() {
        return R.ok("已退出登录", null);
    }
}
