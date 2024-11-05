import lodash from "lodash";
import { log } from "Logger";
import express = require("express");

function replaceInObj(obj, keyForSearch: string, valueForReplace: any) {
    if (!lodash.isObject(obj)) {
        return;
    }
    const keys = Object.keys(obj);
    for (const key of keys) {
        if (key === keyForSearch) {
            obj[key] = valueForReplace;
        } else if (lodash.isObject(obj[key])) {
            replaceInObj(obj[key], keyForSearch, valueForReplace);
        }
    }
}

export const apolloLogger = {
    async requestDidStart(ctx) {
        // make a copy of the request and replace sensitive auth
        // information
        const request: express.Request = lodash.cloneDeep(ctx.request || {});
        replaceInObj(request, "password", "******");
        replaceInObj(request, "currentPassword", "******");
        replaceInObj(request, "newPassword", "******");

        const origin = ctx.request?.headers?.origin || "unknown";

        // log request information
        const user = ctx.context?.user;
        if (!user) {
            log.debug(`Anonymous request - origin: ${origin}.`, request);
        } else {
            log.debug(
                `Request by user ${user.firstName} ${user.lastName} (${user.id}) - origin: ${origin}.`,
                request
            );
        }

        return {
            async didEncounterErrors(requestContext) {
                log.error(`GraphQL request error.`);
            },
            async willSendResponse(requestContext) {
                log.debug(`Sending GraphQL response.`, requestContext.response);
            },
        };
    },
};