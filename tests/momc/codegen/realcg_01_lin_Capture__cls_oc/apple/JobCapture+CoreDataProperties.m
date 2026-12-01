//
//  JobCapture+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "JobCapture+CoreDataProperties.h"

@implementation JobCapture (CoreDataProperties)

+ (NSFetchRequest<JobCapture *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"JobCapture"];
}

@dynamic accessCode;
@dynamic coverImage;
@dynamic date;
@dynamic enableSync;
@dynamic expiresAt;
@dynamic identifier;
@dynamic labels;
@dynamic lastModifiedDateFromLastRefresh;
@dynamic logoUrl;
@dynamic metaContactPhone;
@dynamic metaLabId;
@dynamic metaLabName;
@dynamic metaStudioEmail;
@dynamic metaStudioId;
@dynamic metaStudioLogo;
@dynamic metaStudioName;
@dynamic name;
@dynamic qrEnabled;
@dynamic reportingCode;
@dynamic status;
@dynamic studioId;
@dynamic studioName;
@dynamic type;
@dynamic localSubjectList;
@dynamic moveImageList;
@dynamic ownerList;
@dynamic subjectList;

@end
