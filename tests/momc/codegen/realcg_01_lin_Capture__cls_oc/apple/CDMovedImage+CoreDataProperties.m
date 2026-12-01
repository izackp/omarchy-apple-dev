//
//  CDMovedImage+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "CDMovedImage+CoreDataProperties.h"

@implementation CDMovedImage (CoreDataProperties)

+ (NSFetchRequest<CDMovedImage *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"MovedImage"];
}

@dynamic filePath;
@dynamic jobId;
@dynamic lastUploadError;
@dynamic sourceSubjectId;
@dynamic targetSubjectId;
@dynamic url;
@dynamic job;
@dynamic subject;

@end
