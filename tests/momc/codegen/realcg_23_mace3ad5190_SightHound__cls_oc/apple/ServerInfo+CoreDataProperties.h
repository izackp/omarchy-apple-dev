//
//  ServerInfo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "ServerInfo+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface ServerInfo (CoreDataProperties)

+ (NSFetchRequest<ServerInfo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *detectionBoxesDisabled;
@property (nullable, nonatomic, copy) NSNumber *didRegisterForPushState;
@property (nullable, nonatomic, copy) NSNumber *hasRetrievedAnAlertUID;
@property (nullable, nonatomic, copy) NSString *ipAddress;
@property (nullable, nonatomic, copy) NSNumber *lastAlertUID;
@property (nullable, nonatomic, copy) NSDate *lastLogin;

@end

NS_ASSUME_NONNULL_END
