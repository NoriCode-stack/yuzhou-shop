package com.yuzhou.web.controller;

import com.yuzhou.common.exception.BizException;
import com.yuzhou.common.result.ResultCode;
import com.yuzhou.common.util.JwtUtil;
import org.springframework.util.StringUtils;

/**
 * 控制器基类：从请求头解析当前登录用户
 */
public abstract class BaseController {

    protected Long currentUserId(String authorization) {
        if (!StringUtils.hasText(authorization)) {
            throw new BizException(ResultCode.UNAUTHORIZED);
        }
        String token = authorization.startsWith("Bearer ") ? authorization.substring(7) : authorization;
        try {
            return JwtUtil.getUserId(token);
        } catch (Exception e) {
            throw new BizException(ResultCode.UNAUTHORIZED);
        }
    }
}
